"""Overlay TeX Live package installer for reused (non-private) TeX installations.

Downloads individual TeX Live `.tar.xz` archives from the matching year's repository into
`$ROSETTEX_HOME/texmf`, leaving the system/reused TeX tree untouched.
"""

from dataclasses import dataclass, field
import hashlib
import json
import lzma
import os
import re
import shutil
import subprocess
import tarfile
import time
import urllib.error
import urllib.request
from pathlib import Path

from rosettex import __version__
from rosettex.build.texbin import find_tex, rosettex_home, tex_env

CURRENT_REPO = "https://mirror.ctan.org/systems/texlive/tlnet"
HISTORIC_REPOS = (
    "https://ftp.math.utah.edu/pub/tex/historic/systems/texlive/{year}/tlnet-final",
    "https://ftp.tu-chemnitz.de/pub/tug/historic/systems/texlive/{year}/tlnet-final",
)
CACHE_MAX_AGE = 7 * 86400  # refresh current-year tlpdb after 7 days
_FONT_EXTS = frozenset({".otf", ".ttf", ".ttc", ".pfb", ".tfm", ".fontspec"})
_ARCH_MARKERS = ("linux", "darwin", "windows", "win32", "freebsd", "netbsd", "openbsd", "solaris", "cygwin")
_PROBE_PRIORITY = (".sty", ".cls", ".otf", ".ttf", ".ttc", ".tfm", ".def", ".fd", ".cfg", ".bst", ".lua", ".tex")
_MAP_DIRECTIVES = {"addMap": "Map", "addMixedMap": "MixedMap", "addKanjiMap": "KanjiMap"}


class TexpkgError(RuntimeError):
    pass


class RepoUnavailable(TexpkgError):
    pass


@dataclass
class PackageInfo:
    name: str
    depends: list[str] = field(default_factory=list)
    containersize: int = 0
    containerchecksum: str = ""
    runfiles: list[str] = field(default_factory=list)
    maps: list[str] = field(default_factory=list)
    has_binfiles: bool = False


@dataclass
class Resolution:
    packages: list[str]
    download_bytes: int
    unresolved: list[str]
    needs_binaries: list[str]
    by_name: dict[str, str]


@dataclass
class TlpdbIndex:
    year: int
    repo: str
    packages: dict[str, PackageInfo]
    by_base: dict[str, list[str]]
    by_base_lower: dict[str, list[str]]
    font_stems: dict[str, list[str]]  # lowercased stem (no spaces) -> package names


_INDEX_CACHE: dict[tuple[str, int, float], TlpdbIndex] = {}


def _is_arch_pkg(name: str) -> bool:
    if name.endswith(".ARCH"):
        return True
    if "." not in name or name.startswith(("00texlive.", "texlive.")):
        return False
    suffix = name.split(".", 1)[1].lower()
    return any(m in suffix for m in _ARCH_MARKERS)


def _is_meta_pkg(name: str) -> bool:
    return name.startswith(("collection-", "scheme-", "00texlive.", "texlive.infra"))


def _needs_binaries(pkg: PackageInfo) -> bool:
    if pkg.has_binfiles or _is_arch_pkg(pkg.name):
        return True
    if not pkg.runfiles and any(d.endswith(".ARCH") or _is_arch_pkg(d) for d in pkg.depends):
        return True
    return False


def _repo_dir(year: int) -> Path:
    return rosettex_home() / "texmf-repo" / str(year)


def _overlay_dir() -> Path:
    return rosettex_home() / "texmf"


def installed_packages() -> dict[str, dict]:
    p = _overlay_dir() / "installed.json"
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except (OSError, ValueError):
        return {}


def _save_installed(data: dict[str, dict]) -> None:
    root = _overlay_dir()
    root.mkdir(parents=True, exist_ok=True)
    tmp = root / "installed.json.tmp"
    tmp.write_text(json.dumps(data, indent=1, sort_keys=True), encoding="utf-8")
    os.replace(tmp, root / "installed.json")


def _fetch_stream(url: str, dest: Path, deadline: float | None = None) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    part = dest.with_name(dest.name + ".part")
    req = urllib.request.Request(url, headers={"User-Agent": f"rosettex/{__version__}"})
    with urllib.request.urlopen(req, timeout=60) as r, open(part, "wb") as f:
        while chunk := r.read(1 << 20):
            f.write(chunk)
            if deadline is not None and time.monotonic() > deadline:
                raise TimeoutError("deadline reached while fetching tlpdb")
    os.replace(part, dest)


def _tlpdb_release_year(xz_path: Path) -> int | None:
    """Read the TeX Live release year from the 00texlive.config record in texlive.tlpdb.xz."""
    in_cfg = False
    try:
        with lzma.open(xz_path, "rt", encoding="utf-8", errors="replace") as f:
            for i, line in enumerate(f):
                if i > 2000 and not in_cfg:
                    break
                s = line.strip()
                if not s:
                    if in_cfg:
                        break
                    continue
                if s == "name 00texlive.config":
                    in_cfg = True
                elif in_cfg:
                    m = re.match(r"^(?:depend\s+release/|release\s+)(\d{4})\b", s)
                    if m:
                        return int(m.group(1))
    except (OSError, lzma.LZMAError):
        return None
    return None


def _write_repo_meta(year: int, repo: str, is_current: bool) -> None:
    d = _repo_dir(year)
    d.mkdir(parents=True, exist_ok=True)
    tmp = d / "repo.json.tmp"
    tmp.write_text(
        json.dumps({"repo": repo, "fetched": time.time(), "is_current": is_current}, indent=1),
        encoding="utf-8",
    )
    os.replace(tmp, d / "repo.json")


def ensure_tlpdb(year: int, deadline: float | None = None) -> tuple[Path, str]:
    """Ensure `<home>/texmf-repo/<year>/texlive.tlpdb.xz` is cached and return `(path, repo_url)`."""
    d = _repo_dir(year)
    xz = d / "texlive.tlpdb.xz"
    meta_path = d / "repo.json"
    if xz.is_file() and meta_path.is_file():
        try:
            meta = json.loads(meta_path.read_text(encoding="utf-8"))
            repo = meta.get("repo")
            is_current = bool(meta.get("is_current"))
            fetched = float(meta.get("fetched") or 0)
            if repo and (not is_current or (time.time() - fetched) < CACHE_MAX_AGE):
                return xz, repo
        except (OSError, ValueError):
            pass

    repo_root = rosettex_home() / "texmf-repo"
    repo_root.mkdir(parents=True, exist_ok=True)
    tmp = repo_root / f"texlive.tlpdb.{os.getpid()}.xz"
    errors: list[str] = []

    # 1. Try current tlnet and check if its release year matches `year`.
    try:
        _fetch_stream(f"{CURRENT_REPO}/tlpkg/texlive.tlpdb.xz", tmp, deadline=deadline)
        rel_year = _tlpdb_release_year(tmp)
        if rel_year == year:
            d.mkdir(parents=True, exist_ok=True)
            os.replace(tmp, xz)
            _write_repo_meta(year, CURRENT_REPO, is_current=True)
            return xz, CURRENT_REPO
        if rel_year is not None:
            # Cache the current release under its own year so we don't waste the download.
            cur_dir = _repo_dir(rel_year)
            cur_dir.mkdir(parents=True, exist_ok=True)
            os.replace(tmp, cur_dir / "texlive.tlpdb.xz")
            _write_repo_meta(rel_year, CURRENT_REPO, is_current=True)
        else:
            tmp.unlink(missing_ok=True)
    except (OSError, urllib.error.URLError, TimeoutError) as exc:
        tmp.unlink(missing_ok=True)
        errors.append(f"{CURRENT_REPO}: {exc}")

    # 2. Try historic tlnet-final mirrors for `year`.
    for tmpl in HISTORIC_REPOS:
        if deadline is not None and time.monotonic() > deadline:
            break
        repo_url = tmpl.format(year=year)
        try:
            _fetch_stream(f"{repo_url}/tlpkg/texlive.tlpdb.xz", tmp, deadline=deadline)
            rel_year = _tlpdb_release_year(tmp)
            if rel_year is None or rel_year == year:
                d.mkdir(parents=True, exist_ok=True)
                os.replace(tmp, xz)
                _write_repo_meta(year, repo_url, is_current=False)
                return xz, repo_url
            tmp.unlink(missing_ok=True)
        except (OSError, urllib.error.URLError, TimeoutError) as exc:
            tmp.unlink(missing_ok=True)
            errors.append(f"{repo_url}: {exc}")

    raise RepoUnavailable(f"TeX Live {year} repository unreachable ({'; '.join(errors) or 'no mirrors'})")


def _parse_tlpdb(tlpdb_path: Path, year: int, repo: str) -> TlpdbIndex:
    packages: dict[str, PackageInfo] = {}
    by_base: dict[str, list[str]] = {}
    by_base_lower: dict[str, list[str]] = {}
    font_stems: dict[str, list[str]] = {}

    cur: PackageInfo | None = None
    in_runfiles = False

    def flush(pkg: PackageInfo | None) -> None:
        if pkg is None or not pkg.name:
            return
        packages[pkg.name] = pkg
        if _is_meta_pkg(pkg.name) or _is_arch_pkg(pkg.name):
            return
        for rf in pkg.runfiles:
            base = rf.rsplit("/", 1)[-1]
            if not base:
                continue
            by_base.setdefault(base, []).append(pkg.name)
            bl = base.lower()
            by_base_lower.setdefault(bl, []).append(pkg.name)
            dot = bl.rfind(".")
            if dot > 0 and bl[dot:] in _FONT_EXTS:
                stem = bl[:dot].replace(" ", "")
                lst = font_stems.setdefault(stem, [])
                if pkg.name not in lst:
                    lst.append(pkg.name)

    opener = lzma.open if tlpdb_path.suffix == ".xz" else open
    with opener(tlpdb_path, "rt", encoding="utf-8", errors="replace") as f:
        for raw in f:
            line = raw.rstrip("\r\n")
            if not line:
                flush(cur)
                cur = None
                in_runfiles = False
                continue
            if line[0] == " ":
                if in_runfiles and cur is not None:
                    path = line.strip()
                    if path.startswith(("texmf-dist/", "RELOC/")):
                        cur.runfiles.append(path)
                continue
            in_runfiles = False
            if line.startswith("name "):
                flush(cur)
                cur = PackageInfo(name=line[5:].strip())
            elif cur is None:
                continue
            elif line.startswith("depend "):
                dep = line[7:].strip()
                if dep and "/" not in dep and not dep.startswith(("setting_", "opt_", "HARD")):
                    cur.depends.append(dep)
            elif line.startswith("containersize "):
                try:
                    cur.containersize = int(line[14:].strip())
                except ValueError:
                    pass
            elif line.startswith("containerchecksum "):
                cur.containerchecksum = line[18:].strip()
            elif line.startswith("runfiles"):
                in_runfiles = True
            elif line.startswith("execute "):
                parts = line.split()
                if len(parts) >= 3 and parts[1] in _MAP_DIRECTIVES:
                    cur.maps.append(f"{_MAP_DIRECTIVES[parts[1]]} {parts[2]}")
            elif line.startswith("binfiles"):
                cur.has_binfiles = True

    flush(cur)
    return TlpdbIndex(
        year=year,
        repo=repo,
        packages=packages,
        by_base=by_base,
        by_base_lower=by_base_lower,
        font_stems=font_stems,
    )


def load_index(year: int, deadline: float | None = None, tlpdb_path: Path | None = None) -> TlpdbIndex:
    if tlpdb_path is not None and tlpdb_path.is_file():
        src, repo = tlpdb_path, CURRENT_REPO
    else:
        src, repo = ensure_tlpdb(year, deadline=deadline)
    key = (str(src), year, src.stat().st_mtime)
    idx = _INDEX_CACHE.get(key)
    if idx is None:
        idx = _parse_tlpdb(src, year, repo)
        _INDEX_CACHE[key] = idx
    return idx


def _match_name(index: TlpdbIndex, name: str) -> str | None:
    """Match a missing file name or font name to its owning TeX Live package."""
    q = name.strip()
    if not q:
        return None
    # 1. Exact basename match (case-sensitive)
    hits = index.by_base.get(q)
    if hits:
        return hits[0]
    # 2. Case-insensitive basename match when an extension is present
    ql = q.lower()
    if "." in ql:
        hits = index.by_base_lower.get(ql)
        if hits:
            return hits[0]
    # 3. Case-insensitive stem match for fonts (e.g. "Harano Aji Mincho" or "NotoSerif-Regular")
    stem = Path(ql).stem if "." in ql else ql
    stem_ns = stem.replace(" ", "")
    for cand in (stem, stem_ns):
        hits = index.font_stems.get(cand)
        if hits:
            return hits[0]
    prefix = stem_ns + "-"
    for fst, pkgs in index.font_stems.items():
        if fst.startswith(prefix):
            return pkgs[0]
    # 4. Direct package name match as last resort (only if not meta/arch)
    if q in index.packages and not _is_meta_pkg(q) and not _is_arch_pkg(q):
        return q
    return None


def _probe_file(pkg: PackageInfo) -> str | None:
    """Pick a representative runfile basename to test whether `pkg` is already present via kpsewhich."""
    best: tuple[int, str] | None = None
    for rf in pkg.runfiles:
        base = rf.rsplit("/", 1)[-1]
        if not base:
            continue
        ext = Path(base).suffix.lower()
        prio = _PROBE_PRIORITY.index(ext) if ext in _PROBE_PRIORITY else len(_PROBE_PRIORITY)
        if best is None or prio < best[0]:
            best = (prio, base)
            if prio == 0:
                break
    return best[1] if best else None


def _kpsewhich_found(names: list[str]) -> set[str]:
    if not names:
        return set()
    kpse = find_tex("kpsewhich")
    if not kpse:
        return set()
    try:
        r = subprocess.run(
            [kpse, *names],
            capture_output=True,
            text=True,
            stdin=subprocess.DEVNULL,
            env=tex_env(),
            timeout=60,
        )
    except (OSError, subprocess.SubprocessError):
        return set()
    return {Path(line.strip()).name for line in r.stdout.splitlines() if line.strip()}


def resolve(
    names: list[str], year: int, deadline: float | None = None, tlpdb_path: Path | None = None
) -> Resolution:
    """Resolve missing file/font names into the TeX Live packages (and transitive dependencies)
    not already present in the reused TeX or the overlay."""
    index = load_index(year, deadline=deadline, tlpdb_path=tlpdb_path)
    installed = installed_packages()

    by_name: dict[str, str] = {}
    unresolved: list[str] = []
    needs_binaries: list[str] = []
    roots: list[str] = []
    direct_probes: dict[str, str] = {}  # pkg -> the missing file basename itself, if it has one

    for name in names:
        pkg_name = _match_name(index, name)
        if not pkg_name:
            if name not in unresolved:
                unresolved.append(name)
            continue
        pkg = index.packages[pkg_name]
        if _needs_binaries(pkg):
            if name not in needs_binaries:
                needs_binaries.append(name)
            continue
        by_name[name] = pkg_name
        if pkg_name not in roots:
            roots.append(pkg_name)
        if "." in name and pkg_name not in direct_probes:
            direct_probes[pkg_name] = name

    # Expand transitive dependencies (dependencies first, skip meta/arch packages).
    closure: list[str] = []
    seen: set[str] = set()

    def visit(pkg_name: str) -> None:
        if pkg_name in seen or _is_meta_pkg(pkg_name) or _is_arch_pkg(pkg_name):
            return
        pkg = index.packages.get(pkg_name)
        if pkg is None or _needs_binaries(pkg):
            return
        seen.add(pkg_name)
        for dep in pkg.depends:
            visit(dep)
        closure.append(pkg_name)

    for r in roots:
        visit(r)

    # Filter out packages already in installed.json or already found by kpsewhich.
    probes: dict[str, str] = {}
    for pkg_name in closure:
        if pkg_name in installed:
            continue
        probe = direct_probes.get(pkg_name) or _probe_file(index.packages[pkg_name])
        if probe:
            probes[pkg_name] = probe

    found = _kpsewhich_found(list(dict.fromkeys(probes.values())))
    needed: list[str] = []
    for pkg_name in closure:
        if pkg_name in installed:
            continue
        probe = probes.get(pkg_name)
        if probe and probe in found:
            continue
        needed.append(pkg_name)

    total_bytes = sum(index.packages[p].containersize for p in needed)
    return Resolution(
        packages=needed,
        download_bytes=total_bytes,
        unresolved=unresolved,
        needs_binaries=needs_binaries,
        by_name=by_name,
    )


def _sha512(p: Path) -> str:
    h = hashlib.sha512()
    with open(p, "rb") as f:
        while chunk := f.read(1 << 20):
            h.update(chunk)
    return h.hexdigest()


def _merge_tree(src: Path, dst: Path) -> None:
    dst.mkdir(parents=True, exist_ok=True)
    for root, dirs, files in os.walk(src):
        rel = Path(root).relative_to(src)
        target_dir = dst / rel
        target_dir.mkdir(parents=True, exist_ok=True)
        for fn in files:
            os.replace(Path(root) / fn, target_dir / fn)


def _run_mktexlsr(texmf: Path) -> str | None:
    """Refresh ls-R for `texmf`. Returns None on success, else an error message."""
    mktexlsr = find_tex("mktexlsr") or find_tex("texhash")
    if not mktexlsr:
        return "mktexlsr not found"
    try:
        r = subprocess.run(
            [mktexlsr, str(texmf)],
            capture_output=True,
            text=True,
            stdin=subprocess.DEVNULL,
            env=tex_env(),
            timeout=60,
        )
        if r.returncode != 0:
            detail = (r.stderr or r.stdout or "").strip().splitlines()
            msg = f": {detail[-1]}" if detail else ""
            return f"mktexlsr exited with code {r.returncode}{msg}"
        return None
    except (OSError, subprocess.SubprocessError) as exc:
        return f"mktexlsr failed: {exc}"


def _run_updmap(maps: list[str]) -> str | None:
    """Register newly installed Type 1 font map files in ROSETTEX_HOME/texmf-config and refresh maps.
    Returns None on success, else an error message."""
    updmap_user = find_tex("updmap-user")
    cmd = [updmap_user, "--quiet"] if updmap_user else None
    if cmd is None:
        updmap = find_tex("updmap")
        if updmap:
            cmd = [updmap, "--user", "--quiet"]
    if cmd is None:
        return "updmap-user not found"
    cfg = rosettex_home() / "texmf-config" / "web2c" / "updmap.cfg"
    cfg.parent.mkdir(parents=True, exist_ok=True)
    existing = cfg.read_text(encoding="utf-8").splitlines() if cfg.is_file() else []
    seen = set(existing)
    added = [m for m in maps if m not in seen and not seen.add(m)]
    if added:
        cfg.write_text("\n".join(existing + added) + "\n", encoding="utf-8")
    try:
        r = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            stdin=subprocess.DEVNULL,
            env=tex_env(),
            timeout=60,
        )
        if r.returncode != 0:
            detail = (r.stderr or r.stdout or "").strip().splitlines()
            msg = f": {detail[-1]}" if detail else ""
            return f"updmap-user exited with code {r.returncode}{msg}"
        return None
    except (OSError, subprocess.SubprocessError) as exc:
        return f"updmap-user failed: {exc}"


def install(pkgs: list[str], year: int, deadline: float | None = None) -> dict:
    """Download, verify (SHA-512), extract into `$ROSETTEX_HOME/texmf`, and refresh ls-R.

    Uses a file lock so parallel builds do not race on the overlay tree.
    Returns `{ok, installed, download_bytes, partial, error?}`.
    """
    from rosettex.toolchain import _download

    home = rosettex_home()
    home.mkdir(parents=True, exist_ok=True)
    dl_deadline = deadline if deadline is not None else time.monotonic() + 10**9

    lock = open(home / "texmf.lock", "w", encoding="utf-8")
    try:
        if os.name == "posix":
            import fcntl

            fcntl.flock(lock, fcntl.LOCK_EX)

        index = load_index(year, deadline=deadline)
        installed = installed_packages()
        texmf = _overlay_dir()
        dl_dir = home / "texmf-dl" / str(year)
        dl_dir.mkdir(parents=True, exist_ok=True)

        done_pkgs: list[str] = []
        dl_bytes = 0
        partial = False

        for pkg_name in pkgs:
            if pkg_name in installed:
                continue
            info = index.packages.get(pkg_name)
            if info is None or _needs_binaries(info):
                raise TexpkgError(f"package not installable in overlay: {pkg_name}")
            if not info.containerchecksum:
                raise TexpkgError(f"missing SHA-512 checksum in tlpdb for {pkg_name}")
            if deadline is not None and time.monotonic() > deadline:
                partial = True
                break

            url = f"{index.repo}/archive/{pkg_name}.tar.xz"
            archive = dl_dir / f"{pkg_name}.tar.xz"

            if not archive.is_file():
                last_exc: Exception | None = None
                finished = False
                for attempt in range(3):
                    try:
                        finished = _download(url, archive, info.containersize or 1, dl_deadline)
                        last_exc = None
                        break
                    except (OSError, urllib.error.URLError) as exc:
                        last_exc = exc
                        if attempt < 2 and time.monotonic() < dl_deadline:
                            time.sleep(2 * (attempt + 1))
                if last_exc is not None:
                    raise TexpkgError(f"download failed for {pkg_name}: {last_exc}") from last_exc
                if not finished:
                    partial = True
                    break

            if _sha512(archive) != info.containerchecksum:
                archive.unlink(missing_ok=True)
                raise TexpkgError(f"SHA-512 mismatch for {pkg_name}")

            tmp = home / f"texmf.extract.{os.getpid()}.tmp"
            shutil.rmtree(tmp, ignore_errors=True)
            tmp.mkdir(parents=True)
            try:
                with tarfile.open(archive, "r:xz") as tf:
                    tf.extractall(tmp, filter="data")
                shutil.rmtree(tmp / "tlpkg", ignore_errors=True)
                td = tmp / "texmf-dist"
                if td.is_dir():
                    _merge_tree(td, texmf)
                    shutil.rmtree(td, ignore_errors=True)
                _merge_tree(tmp, texmf)
            finally:
                shutil.rmtree(tmp, ignore_errors=True)

            size = archive.stat().st_size if archive.is_file() else info.containersize
            archive.unlink(missing_ok=True)
            installed[pkg_name] = {
                "year": year,
                "size": size,
                "sha512": info.containerchecksum,
            }
            _save_installed(installed)
            done_pkgs.append(pkg_name)
            dl_bytes += size

        mk_err: str | None = None
        if done_pkgs:
            mk_err = _run_mktexlsr(texmf)
            if mk_err is None:
                maps = [m for p in done_pkgs for m in index.packages[p].maps]
                if maps:
                    mk_err = _run_updmap(maps)

        out = {
            "ok": not partial and mk_err is None,
            "installed": done_pkgs,
            "download_bytes": dl_bytes,
            "partial": partial,
        }
        if mk_err is not None:
            out["error"] = mk_err
        return out
    finally:
        lock.close()
