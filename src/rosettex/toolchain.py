"""Private TinyTeX (`rosettex setup`) and the toolchain check (`rosettex doctor`). Spec §12."""

import hashlib
import json
import os
import platform
import re
import shutil
import subprocess
import sys
import tarfile
import time
import urllib.request
import zipfile
from concurrent.futures import ThreadPoolExecutor
from importlib import resources
from pathlib import Path

from rosettex import __version__, texpkg
from rosettex.build.texbin import (
    MIN_TL_YEAR,
    discover_tex,
    find_tex,
    pick_tex,
    private_bindir,
    rosettex_home,
    tex_env,
    texbin_dir,
    toolchain_state,
)

# Pinned TinyTeX-1 release (github.com/rstudio/tinytex-releases, tag v2026.11 = TeX Live 2026).
# Only linux-x86_64 is exercised; the other entries are written from the release API metadata (sizes + sha256 digests).
TINYTEX = "v2026.11"
_RELEASE_URL = f"https://github.com/rstudio/tinytex-releases/releases/download/{TINYTEX}/"
ASSETS = {
    "linux-x86_64": (
        "TinyTeX-1-linux-x86_64-v2026.11.tar.xz",
        53616060,
        "5b75befa848deae702ae6fa12ff0eef3f110d7e4e2a979ae99f101eba3c9c70d",
    ),
    "linux-arm64": (
        "TinyTeX-1-linux-arm64-v2026.11.tar.xz",
        53792928,
        "b351c365e4085a179c8d76fddadff612d4e4fd16a946953fb8b9d331f4f7344a",
    ),
    "linuxmusl-x86_64": (
        "TinyTeX-1-linuxmusl-x86_64-v2026.11.tar.xz",
        55124708,
        "4481aa5aeccebe37dc4270d12703ccfd75ac01e7490547be082b1c592092f9c2",
    ),
    "darwin": (
        "TinyTeX-1-darwin-v2026.11.tar.xz",
        67211812,
        "9416a257c4caea2f82351fa2f89252b8bd75dceeb0ce6e442d25530b1922a02d",
    ),
    # TinyTeX-1 for Windows ships only as a self-extracting .exe; keep the .zip archive and apply the same minimal BASE.
    "win32": (
        "TinyTeX-v2026.11.zip",
        247432160,
        "a13d14ba987873d1bdf81773f5bdfcc34537882b825dd2134f61eb6ee21d5f69",
    ),
}
# fontsextra members that rosettex's own preambles load by file name (build/preamble.py; doctor fails without them)
FONTS = ["cm-unicode", "noto", "tempora", "arimo"]
# Minimal base on top of TinyTeX-1 so `doctor` passes (every CORE file + latin profile + babel-english).
# TinyTeX-1 already ships luahbtex, luaotfload, fontspec, babel, hyperref, amsmath, graphics, natbib, helvetic;
# listing them here keeps the contract explicit. Language packs and paper packages install on demand at build.
BASE = [
    "luahbtex",  # LuaHBTeX engine
    "luaotfload",  # OpenType/TrueType font loader
    *FONTS,  # NotoSerif/Sans/Mono, cmunrm, Tempora, Arimo
    "fontspec",  # fontspec.sty
    "babel",  # babel.sty
    "babel-english",  # `english` babel option used across non-Latin script preambles (3 KB)
    "polyglossia",  # polyglossia.sty
    "luatexja",  # luatexja-fontspec.sty (+ luatexbase, ctablestack)
    "xecjk",  # xeCJK.sty (ctex excluded below; installs on demand if XeLaTeX is used)
    "hyperref",  # hyperref.sty (+ nameref)
    "amsmath",  # amsmath.sty
    "graphics",  # graphicx.sty
    "luatex85",  # luatex85.sty
    "algorithms",  # algorithm.sty
    "natbib",  # natbib.sty
    "helvetic",  # phvr7t.tfm
    "vntex",  # t5enc.def
]
# Skip collection-fontsextra/yb-book (huge font bundle) and ctex (pulls 65 MB of legacy cjk/arphic/wadalab/beamer/uptex).
EXCLUDE = {"collection-fontsextra", "yb-book", "ctex"}
BATCH = 300  # packages per tlmgr call; the budget is checked between calls (tlmgr is never stopped mid-run)
PACKAGES_MB = 51  # compressed containers of the BASE closure on top of TinyTeX-1 (16 packages, TL 2026)
DISK_MB = 350  # approximate disk usage after setup (measured on linux-x86_64: 347 MB)
REPO = "https://mirror.ctan.org/systems/texlive/tlnet"
CORE = [
    "fontspec.sty", "babel.sty", "polyglossia.sty", "luatexja-fontspec.sty", "xeCJK.sty", "hyperref.sty",
    "amsmath.sty", "graphicx.sty", "luatex85.sty", "algorithm.sty", "natbib.sty", "phvr7t.tfm", "t5enc.def",
    "NotoSerif-Regular.ttf", "NotoSans-Regular.ttf", "NotoSansMono-Regular.ttf", "cmunrm.otf",
    "Tempora-Regular.otf", "Arimo-Regular.ttf",
]
# one language per script profile (data/scripts/*.json)
PROFILE_LANG = {
    "latin": "vi", "cyrillic": "ru", "han": "zh-Hans", "kana": "ja", "hangul": "ko", "arabic": "ar",
    "devanagari": "hi", "bengali": "bn", "tamil": "ta", "telugu": "te", "gujarati": "gu", "kannada": "kn",
    "thai": "th", "myanmar": "my", "ethiopic": "am",
}


def _argv(*parts) -> list[str]:
    return ["rosettex", *[str(p) for p in parts]]


def _save_state(st: dict) -> None:
    home = rosettex_home()
    home.mkdir(parents=True, exist_ok=True)
    tmp = home / "toolchain.json.tmp"
    tmp.write_text(json.dumps(st, indent=1), encoding="utf-8")
    os.replace(tmp, home / "toolchain.json")


def _private_tlmgr() -> Path | None:
    for d in sorted((rosettex_home() / "texlive" / "bin").glob("*")):
        for n in ("tlmgr", "tlmgr.bat"):
            if (d / n).is_file():
                return d / n
    return None


def tlmgr_path() -> str | None:
    """The private tlmgr when the private TinyTeX is the active TeX, else None (system TeX is never modified)."""
    _, source = texbin_dir()
    p = _private_tlmgr()
    return str(p) if source == "private" and p else None


def _is_musl() -> bool:
    if platform.libc_ver()[0] == "glibc":
        return False
    try:
        r = subprocess.run(["ldd", "--version"], capture_output=True, text=True, timeout=5)
        if "musl" in (r.stdout + r.stderr).lower():
            return True
    except (OSError, subprocess.SubprocessError):
        pass
    return any(Path("/lib").glob("ld-musl-*.so.*"))


def _asset() -> tuple[str, int, str]:
    if sys.platform.startswith("linux"):
        mach = platform.machine().lower()
        if mach in ("x86_64", "amd64"):
            key = "linuxmusl-x86_64" if _is_musl() else "linux-x86_64"
        elif mach in ("aarch64", "arm64") and not _is_musl():
            key = "linux-arm64"
        else:
            key = ""
    else:
        key = sys.platform
    if key not in ASSETS:
        raise RuntimeError(
            f"no pinned TinyTeX for {sys.platform}/{platform.machine()}; use 'rosettex setup --tex system'"
        )
    return ASSETS[key]


def _download(url: str, dest: Path, size: int, deadline: float) -> bool:
    """Resumable download to dest (via dest.part + Range). False when the budget ran out."""
    part = dest.with_name(dest.name + ".part")
    have = part.stat().st_size if part.exists() else 0
    if have >= size:
        os.replace(part, dest)
        return True
    req = urllib.request.Request(url, headers={"User-Agent": f"rosettex/{__version__}"})
    if have:
        req.add_header("Range", f"bytes={have}-")
    with urllib.request.urlopen(req, timeout=60) as r:
        mode = "ab" if have and r.status == 206 else "wb"
        with open(part, mode) as f:
            while chunk := r.read(1 << 20):
                f.write(chunk)
                if time.monotonic() > deadline:
                    return False
    os.replace(part, dest)
    return True


def _sha256(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        while chunk := f.read(1 << 20):
            h.update(chunk)
    return h.hexdigest()


def _extract(archive: Path, root: Path) -> None:
    """Unpack into root (= the TinyTeX tree), atomically: a half-extracted tree never sits at root."""
    tmp = root.with_name(root.name + ".tmp")
    shutil.rmtree(tmp, ignore_errors=True)
    tmp.mkdir(parents=True)
    if archive.suffix == ".zip":
        with zipfile.ZipFile(archive) as z:
            z.extractall(tmp)  # zipfile drops absolute paths and '..'
    else:
        with tarfile.open(archive) as t:
            t.extractall(tmp, filter="data")  # refuses absolute paths, '..', links leaving the tree
    entries = list(tmp.iterdir())
    top = entries[0] if len(entries) == 1 and entries[0].is_dir() else tmp  # .TinyTeX/ or TinyTeX/ or flat
    shutil.rmtree(root, ignore_errors=True)
    os.replace(top, root)
    if top is not tmp:
        tmp.rmdir()


def probe_ipv4_only(url: str = REPO + "/tlpkg/texlive.tlpdb.sha512") -> bool:
    """True when the TeX Live repository answers over IPv4 but not over IPv6 (tlmgr downloads with curl)."""
    curl = shutil.which("curl")
    if not curl:
        return False

    def ok(flag: str) -> bool:
        r = subprocess.run(
            [curl, flag, "-fsSL", "--max-time", "20", "-o", os.devnull, "-A", f"rosettex/{__version__}", url],
            capture_output=True,
        )
        return r.returncode == 0

    return not ok("-6") and ok("-4")


def _tlmgr_env() -> dict:
    env = dict(os.environ)
    curl_home = rosettex_home() / "curl"
    if (curl_home / ".curlrc").is_file():
        env["CURL_HOME"] = str(curl_home)
    env["PATH"] = str(_private_tlmgr().parent) + os.pathsep + env.get("PATH", "")
    return env


def _run(cmd: list[str], log: Path) -> bool:
    # Never killed: a tlmgr stopped while it rewrites texlive.tlpdb leaves it truncated (seen: 0 bytes).
    with open(log, "ab") as out:
        out.write(f"\n$ {' '.join(cmd)}\n".encode())
        out.flush()
        return subprocess.run(
            cmd, stdout=out, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL, env=_tlmgr_env()
        ).returncode == 0


def _run_retry(cmd: list[str], log: Path, tries: int = 3) -> bool:
    """tlmgr over mirror.ctan.org: a mirror can fail mid-download; each retry is redirected to another mirror."""
    for attempt in range(tries):
        if _run(cmd, log):
            return True
        if attempt < tries - 1:
            time.sleep(10 * (attempt + 1))
    return False


def _tlpdb(path: Path) -> dict[str, list[str]]:
    deps = {}
    for rec in path.read_text(encoding="utf-8", errors="replace").split("\n\n"):
        m = re.search(r"^name (\S+)", rec, re.M)
        if m:
            deps[m.group(1)] = re.findall(r"^depend (\S+)", rec, re.M)
    return deps


def _missing_packages() -> list[str]:
    """Closure of BASE minus EXCLUDE, minus what is installed, read from the repository
    tlpdb that tlmgr cached during `update --self`."""
    tlpkg = rosettex_home() / "texlive" / "tlpkg"
    remote = _tlpdb(max(tlpkg.glob("texlive.tlpdb.main.*"), key=lambda p: p.stat().st_mtime))
    have = _tlpdb(tlpkg / "texlive.tlpdb")
    arch = _private_tlmgr().parent.name
    seen, todo = [], list(BASE)
    while todo:
        name = todo.pop().replace(".ARCH", f".{arch}")
        if name in EXCLUDE or name in seen or name not in remote:
            continue
        seen.append(name)
        todo += remote[name]
    return [n for n in reversed(seen) if n not in have]  # dependencies first


def _doctor_key(lua: str) -> dict:
    p = Path(lua).resolve()
    st = p.stat()
    key = {"lualatex": str(p), "mtime": st.st_mtime, "size": st.st_size, "rosettex": __version__}
    tlpdb = p.parents[2] / "tlpkg" / "texlive.tlpdb"  # changes on every tlmgr install/remove
    if tlpdb.is_file():
        key["tlpdb_mtime"] = tlpdb.stat().st_mtime
    return key


def cached_green_doctor(lua: str | None = None) -> dict | None:
    """Return the cached green doctor result for `lua` (default active lualatex), or None."""
    lua = lua or find_tex("lualatex")
    if not lua:
        return None
    cache = rosettex_home() / "doctor.json"
    if not cache.is_file():
        return None
    try:
        key = _doctor_key(lua)
        old = json.loads(cache.read_text(encoding="utf-8"))
        if old.get("key") == key and old.get("result", {}).get("ok"):
            return old["result"]
    except (OSError, ValueError):
        pass
    return None


def toolchain_ready() -> tuple[bool, str]:
    """Cheap preflight (no doctor run): True when lualatex is usable (private complete, ROSETTEX_TEXBIN, or
    cached green doctor)."""
    lua = find_tex("lualatex")
    if not lua:
        return False, "lualatex not found"
    _, source = texbin_dir()
    if source in ("private", "ROSETTEX_TEXBIN"):
        return True, source
    if cached_green_doctor(lua):
        return True, source
    return False, "toolchain not set up (doctor has not passed)"


def _doctor_missing_summary(doc: dict) -> str:
    """Short list of missing packages/fonts or failing profiles from a doctor result."""
    missing = [k for k, v in (doc.get("packages") or {}).items() if not v]
    if missing:
        shown = missing[:6]
        extra = f" (+{len(missing) - len(shown)} more)" if len(missing) > len(shown) else ""
        return ", ".join(shown) + extra
    failed = [p["profile"] for p in (doc.get("profiles") or []) if not p.get("ok")]
    if failed:
        shown = failed[:5]
        extra = f" (+{len(failed) - len(shown)} more)" if len(failed) > len(shown) else ""
        return f"failing profiles ({', '.join(shown)}{extra})"
    return doc.get("error") or "doctor checks failed"


def _restore_state(home: Path, prev_raw: str | None) -> None:
    state_path = home / "toolchain.json"
    if prev_raw is None:
        state_path.unlink(missing_ok=True)
    else:
        tmp = home / "toolchain.json.tmp"
        tmp.write_text(prev_raw, encoding="utf-8")
        os.replace(tmp, state_path)


def _base_missing_files(doc: dict) -> list[str]:
    """Files missing from CORE or the latin smoke profile."""
    out: list[str] = []
    for k, v in (doc.get("packages") or {}).items():
        if not v and k not in out:
            out.append(k)
    for p in doc.get("profiles") or []:
        if p.get("profile") == "latin" and not p.get("ok"):
            for f in p.get("missing") or []:
                if f not in out:
                    out.append(f)
    return out


def setup(yes: bool, budget: float | None, tex: str = "auto") -> tuple[dict, int]:
    home = rosettex_home()
    st = toolchain_state()

    try:
        asset_info = _asset()
    except RuntimeError as exc:
        asset_info = None
        asset_err = str(exc)
    else:
        asset_err = ""

    if tex == "auto" and st.get("tex") == "private" and st.get("state") == "complete" and private_bindir():
        return {"ok": True, "state": "complete", "root": str(home / "texlive"), "next_argv": _argv("doctor")}, 0

    system_note = None
    if tex in ("auto", "system"):
        cands = discover_tex(include_private=(tex == "auto"))
        cand = pick_tex([c for c in cands if c.source != "private"])
        if cand is None:
            old = [c for c in cands if isinstance(c.year, int) and c.year < MIN_TL_YEAR]
            if tex == "system":
                if old:
                    msg = f"TeX Live {old[0].year} at {old[0].bindir} is older than TeX Live {MIN_TL_YEAR}"
                    return {
                        "ok": False,
                        "error": "texlive_too_old",
                        "message": msg,
                        "next_action": f"{msg}; run next_argv to set up the private TeX Live.",
                        "next_argv": _argv("setup", "--tex", "private"),
                    }, 2
                return {
                    "ok": False,
                    "error": "lualatex_not_found",
                    "message": "lualatex not found on PATH or known TeX locations",
                    "next_action": "No usable TeX Live found; run next_argv to set up the private TeX Live.",
                    "next_argv": _argv("setup", "--tex", "private"),
                }, 2
            if old:
                system_note = (
                    f"Found TeX Live {old[0].year} at {old[0].bindir}, which is older than TeX Live {MIN_TL_YEAR}."
                )
        else:
            texbin = str(cand.bindir)
            year = cand.year
            state_path = home / "toolchain.json"
            prev_raw = state_path.read_text(encoding="utf-8") if state_path.is_file() else None
            if cand.source != "ROSETTEX_TEXBIN":
                _save_state({"tex": "system", "texbin": texbin, "year": year})

            cached = cached_green_doctor(find_tex("lualatex"))
            if cached:
                return {
                    "ok": True,
                    "tex": "system",
                    "texbin": texbin,
                    "reused": {"texbin": texbin, "year": year},
                    "installed": [],
                    "download_mb": 0.0,
                    "passed": cached.get("passed"),
                    "cached": True,
                    "next_argv": [],
                }, 0

            doc, code = doctor()
            if doc["ok"]:
                return {
                    "ok": True,
                    "tex": "system",
                    "texbin": texbin,
                    "reused": {"texbin": texbin, "year": year},
                    "installed": [],
                    "download_mb": 0.0,
                    "passed": doc["passed"],
                    "next_argv": [],
                }, 0

            base_missing = _base_missing_files(doc)
            res = None
            unresolvable_reason = None
            if isinstance(year, int) and year >= MIN_TL_YEAR and base_missing:
                try:
                    res = texpkg.resolve(base_missing, year)
                except (texpkg.RepoUnavailable, OSError) as exc:
                    unresolvable_reason = str(exc)
                else:
                    if res.needs_binaries:
                        unresolvable_reason = (
                            f"missing files require TeX Live binaries ({', '.join(res.needs_binaries)})"
                        )
                        res = None
                    elif res.unresolved:
                        unresolvable_reason = f"no TeX Live package found for {', '.join(res.unresolved)}"
                        res = None
                    elif not res.packages:
                        unresolvable_reason = f"lacks {_doctor_missing_summary(doc)}"
                        res = None
            else:
                unresolvable_reason = f"lacks {_doctor_missing_summary(doc)}"

            if res is not None:
                dl_mb = round(res.download_bytes / 10**6, 1)
                yes_argv = _argv("setup", "--yes") if tex == "auto" else _argv("setup", "--tex", "system", "--yes")
                if not yes:
                    pkgs_str = ", ".join(res.packages)
                    return {
                        "ok": False,
                        "state": "ask_user",
                        "error": "confirm_install",
                        "tex": "system",
                        "texbin": texbin,
                        "reused": {"texbin": texbin, "year": year},
                        "plan": {"packages": res.packages, "download_mb": dl_mb},
                        "download_bytes": res.download_bytes,
                        "ask_user": {
                            "question": (
                                f"Found TeX Live {year} at {texbin}. It lacks {pkgs_str} ({dl_mb} MB). "
                                f"Download them into {home / 'texmf'}? Your TeX Live is not changed."
                            ),
                            "options": [
                                f"download the missing packages ({dl_mb} MB)",
                                "install a private TeX Live instead",
                                "cancel",
                            ],
                        },
                        "next_action": (
                            "Ask the user; if they agree to download the missing packages, run next_argv; "
                            "to install a private TeX Live instead, run 'rosettex setup --tex private'."
                        ),
                        "next_argv": yes_argv,
                    }, 2

                deadline = time.monotonic() + (budget if budget is not None else 10**9)
                resume_argv = [*yes_argv, *(["--budget", budget] if budget is not None else [])]
                try:
                    inst = texpkg.install(res.packages, year, deadline=deadline)
                except (texpkg.TexpkgError, OSError) as exc:
                    return {
                        "ok": False,
                        "state": "partial",
                        "error": f"overlay install: {exc}",
                        "next_argv": resume_argv,
                    }, 2
                if inst.get("error"):
                    return {
                        "ok": False,
                        "state": "partial",
                        "error": f"overlay install: {inst['error']}",
                        "installed": inst["installed"],
                        "next_argv": resume_argv,
                    }, 2
                if inst["partial"]:
                    return {
                        "ok": False,
                        "state": "partial",
                        "step": "overlay",
                        "installed": inst["installed"],
                        "next_action": "budget used up; rerun to continue",
                        "next_argv": resume_argv,
                    }, 1

                doc, code = doctor(force=True)
                if doc["ok"]:
                    return {
                        "ok": True,
                        "tex": "system",
                        "texbin": texbin,
                        "reused": {"texbin": texbin, "year": year},
                        "installed": inst["installed"],
                        "download_mb": round(inst["download_bytes"] / 10**6, 1),
                        "passed": doc["passed"],
                        "next_argv": [],
                    }, 0
                unresolvable_reason = f"still lacks {_doctor_missing_summary(doc)} after overlay install"

            if tex == "system":
                return {
                    "ok": False,
                    "state": "ask_user",
                    "error": "confirm_install",
                    "tex": "system",
                    "texbin": texbin,
                    "doctor": doc,
                    "ask_user": {
                        "question": (
                            f"The system TeX at {texbin} failed doctor ({unresolvable_reason}). "
                            f"Install rosettex's private TeX Live (TinyTeX {TINYTEX}) instead, or fix the system TeX?"
                        ),
                        "options": ["install the private TeX Live", "keep system TeX and fix it manually"],
                    },
                    "next_action": (
                        f"The system TeX at {texbin} failed doctor ({unresolvable_reason}). Ask the user: "
                        "to install the private TeX Live run next_argv; if they prefer to fix the system TeX, "
                        "install the missing files and run 'rosettex doctor'."
                    ),
                    "next_argv": _argv("setup", "--tex", "private"),
                }, code

            if cand.source != "ROSETTEX_TEXBIN":
                _restore_state(home, prev_raw)
            label = f"TeX Live {year}" if isinstance(year, int) else ("MiKTeX" if year == "miktex" else "TeX")
            system_note = f"Found {label} at {texbin}, but it could not be topped up ({unresolvable_reason})."

    if st.get("tex") == "private" and st.get("state") == "complete" and private_bindir():
        return {"ok": True, "state": "complete", "root": str(home / "texlive"), "next_argv": _argv("doctor")}, 0

    if not asset_info:
        msg = f"{system_note} {asset_err}".strip() if system_note else asset_err
        return {"ok": False, "error": msg, "next_argv": _argv("setup", "--tex", "system")}, 2
    name, size, sha = asset_info

    if not yes:
        install_q = (
            f"Install a private TeX Live (TinyTeX {TINYTEX}) into {home / 'texlive'}? It downloads "
            f"{size // 10**6} MB now and about {PACKAGES_MB} MB of base packages (about {DISK_MB} MB on disk; "
            f"extra languages and paper packages install on demand)."
        )
        question = f"{system_note} {install_q}" if system_note else install_q
        return {
            "ok": False,
            "state": "ask_user",
            "error": "confirm_install",
            "ask_user": {"question": question, "options": ["install the private TeX Live", "cancel"]},
            "download_bytes": size + PACKAGES_MB * 10**6,
            "next_action": (
                "Ask the user; if they agree to install the private TeX Live, run next_argv; "
                "otherwise stop (rosettex cannot build PDFs without a working TeX Live)."
            ),
            "next_argv": _argv("setup", "--tex", "private", "--yes"),
        }, 2

    deadline = time.monotonic() + (budget if budget is not None else 10**9)
    keep = ("done", "seconds", "ipv4_only", "packages_total")
    if st.get("tinytex") != TINYTEX or st.get("asset", name) != name:
        keep = ()  # partial state of another pin: download (and SHA-check) the current asset again
    st = {"tex": "private", "state": "partial", "tinytex": TINYTEX, "asset": name,
          **{k: v for k, v in st.items() if k in keep}}
    st.setdefault("done", [])
    st.setdefault("seconds", {})
    log = home / "setup.log"
    home.mkdir(parents=True, exist_ok=True)
    resume = _argv("setup", "--tex", "private", "--yes", *(["--budget", budget] if budget is not None else []))

    def partial(step: str) -> tuple[dict, int]:
        _save_state(st)
        return {"ok": False, "state": "partial", "step": step, "done": st["done"],
                "next_action": "budget used up; rerun to continue", "next_argv": resume}, 1

    def failed(what: str) -> tuple[dict, int]:
        _save_state(st)
        return {"ok": False, "state": "partial", "error": f"{what} failed; see {log}", "next_argv": resume}, 2

    def step(name_: str, t0: float) -> None:
        st["done"].append(name_)
        st["seconds"][name_] = round(time.monotonic() - t0 + st["seconds"].get(name_, 0), 1)
        _save_state(st)

    archive = home / "dl" / name
    if "download" not in st["done"]:
        t0 = time.monotonic()
        archive.parent.mkdir(parents=True, exist_ok=True)
        try:
            done = _download(_RELEASE_URL + name, archive, size, deadline)
        except OSError as exc:
            _save_state(st)
            return {"ok": False, "state": "partial", "error": f"network: {exc}", "next_argv": resume}, 2
        st["seconds"]["download"] = round(time.monotonic() - t0 + st["seconds"].get("download", 0), 1)
        if not done:
            return partial("download")
        if _sha256(archive) != sha:
            archive.unlink()
            _save_state(st)
            return {"ok": False, "state": "partial", "error": f"SHA-256 mismatch for {name}; deleted, rerun",
                    "next_argv": resume}, 2
        st["done"].append("download")
        _save_state(st)
    if "extract" not in st["done"]:  # a stopped extraction left only texlive.tmp: redo it
        t0 = time.monotonic()
        try:
            _extract(archive, home / "texlive")
        except OSError as exc:
            return failed(f"extract ({exc})")
        step("extract", t0)
        archive.unlink(missing_ok=True)  # ~200-270 MB; a re-extract downloads it again
    if not _private_tlmgr():
        st["done"].remove("extract")  # the tree is unusable: extract again on the rerun
        if not archive.is_file() and "download" in st["done"]:
            st["done"].remove("download")
        return failed("extract (no tlmgr in the extracted tree)")
    if "network" not in st["done"]:
        t0 = time.monotonic()
        ipv4 = probe_ipv4_only()
        if ipv4:
            (home / "curl").mkdir(exist_ok=True)
            (home / "curl" / ".curlrc").write_text("ipv4\n", encoding="ascii")
        else:
            (home / "curl" / ".curlrc").unlink(missing_ok=True)
        st["ipv4_only"] = ipv4
        if not _run([str(_private_tlmgr()), "option", "repository", REPO], log):
            return failed("tlmgr option repository")
        step("network", t0)
    if "packages" not in st["done"]:
        t0 = time.monotonic()
        tl = str(_private_tlmgr())
        # the pinned tlmgr is older than the repository's: tlmgr refuses to install until it updates itself
        if not _run_retry([tl, "update", "--self"], log):
            return failed("tlmgr update --self")
        todo = _missing_packages()
        st.setdefault("packages_total", len(todo))
        while todo:
            if time.monotonic() > deadline:
                st["packages_left"] = len(todo)
                st["seconds"]["packages"] = round(time.monotonic() - t0 + st["seconds"].get("packages", 0), 1)
                return partial("packages")
            # --no-depends: the batch list is already the closure, and the default would pull fontsextra back in
            if not _run_retry([tl, "install", "--no-depends", *todo[:BATCH]], log):
                return failed("tlmgr install")
            todo = todo[BATCH:]
        st.pop("packages_left", None)
        step("packages", t0)
    st["state"] = "complete"
    files = (f for f in (home / "texlive").rglob("*") if f.is_file() and not f.is_symlink())
    st["disk_mb"] = round(sum(f.stat().st_size for f in files) / 10**6)
    _save_state(st)
    return {"ok": True, "state": "complete", "root": str(home / "texlive"), "disk_mb": st["disk_mb"],
            "seconds": st["seconds"], "ipv4_only": st.get("ipv4_only"), "next_argv": _argv("doctor")}, 0


def _smoke(profile: str, lang_code: str, root: Path) -> dict:
    from rosettex.build.driver import missing_files, run_engine
    from rosettex.build.preamble import insert_preamble, language_preamble, marks_sty, preamble_prelude, staged_fonts
    from rosettex.langdata import load_lang

    t0 = time.monotonic()
    lang = load_lang(lang_code)
    d = root / profile
    shutil.rmtree(d, ignore_errors=True)
    d.mkdir(parents=True)
    fonts = resources.files("rosettex.data").joinpath("fonts")
    for f in staged_fonts(lang):
        (d / f).write_bytes(fonts.joinpath(f).read_bytes())
    (d / "rosettex-marks.sty").write_text(marks_sty(), encoding="utf-8")
    (d / "rosettex-preamble.tex").write_text(language_preamble("lua", lang), encoding="utf-8")
    sample = lang.get("sample") or lang["profile"].get("sample", "")
    doc = f"\\documentclass{{article}}\n\\begin{{document}}\n{sample}\n\n1.5 (2.1) [3]\n\\end{{document}}\n"
    (d / "main.tex").write_text(insert_preamble(doc, prelude=preamble_prelude("lua", lang)), encoding="utf-8")
    res = run_engine(d, "main.tex", "lua", timeout=300, auto_install=False)
    log = Path(res.log).read_text(encoding="utf-8", errors="replace") if Path(res.log).exists() else ""
    missing = len(re.findall(r"^Missing character", log, re.M))
    ok = res.ok and missing == 0
    out: dict = {"profile": profile, "lang": lang_code, "ok": ok, "seconds": round(time.monotonic() - t0, 1)}
    if not ok:
        out["error"] = (res.errors[:3] or [f"{missing} missing characters"]) if res.errors or missing else ["no pdf"]
        miss_files = missing_files(log)
        if miss_files:
            out["missing"] = miss_files
    return out


def doctor(force: bool = False) -> tuple[dict, int]:
    home = rosettex_home()
    lua = find_tex("lualatex")
    bindir, source = texbin_dir()
    if not lua:
        return {"ok": False, "error": "lualatex not found", "source": source,
                "next_action": "install a TeX Live first",
                "next_argv": _argv("setup")}, 2
    key = _doctor_key(lua)
    cache = home / "doctor.json"
    if not force:
        old_res = cached_green_doctor(lua)
        if old_res is not None:
            return {**old_res, "source": source, "cached": True}, 0
    t0 = time.monotonic()
    env = tex_env()
    ver = subprocess.run([lua, "--version"], capture_output=True, text=True, env=env).stdout
    year = re.search(r"TeX Live (\d{4})", ver)
    tl_year = int(year.group(1)) if year else None
    kpse = find_tex("kpsewhich")
    found = subprocess.run([kpse, *CORE], capture_output=True, text=True, env=env).stdout.split() if kpse else []
    packages = {c: next((f for f in found if Path(f).name == c), None) for c in CORE}
    root = home / "doctor"
    with ThreadPoolExecutor(4) as ex:
        profiles = list(ex.map(lambda kv: _smoke(kv[0], kv[1], root), PROFILE_LANG.items()))
    if tl_year is not None and tl_year >= MIN_TL_YEAR:
        local_tlpdb: Path | None = None
        if source == "private":
            tlpkg = home / "texlive" / "tlpkg"
            if tlpkg.is_dir():
                cands = list(tlpkg.glob("texlive.tlpdb.main.*"))
                if cands:
                    local_tlpdb = max(cands, key=lambda p: p.stat().st_mtime)
        for p in profiles:
            if not p["ok"] and p.get("missing"):
                try:
                    res = texpkg.resolve(p["missing"], tl_year, tlpdb_path=local_tlpdb)
                except (texpkg.TexpkgError, OSError):
                    break  # repo unreachable: skip remaining profiles
                if res.packages and not res.unresolved and not res.needs_binaries:
                    p["installs_on_first_use"] = {
                        "packages": res.packages,
                        "mb": round(res.download_bytes / 10**6, 1),
                    }
    passed = sum(p["ok"] for p in profiles)
    latin_ok = any(p["profile"] == "latin" and p["ok"] for p in profiles)
    ok = latin_ok and all(packages.values())
    result = {
        "ok": ok,
        "source": source,
        "texbin": str(bindir or Path(lua).parent),
        "lualatex": ver.splitlines()[0] if ver else None,
        "texlive": tl_year,
        "packages": packages,
        "profiles": profiles,
        "passed": f"{passed}/{len(profiles)}",
        "seconds": round(time.monotonic() - t0, 1),
        "next_action": None if ok else "Run next_argv (rosettex setup) to configure a working TeX Live.",
        "next_argv": [] if ok else _argv("setup"),
    }
    if ok:  # only a green result is cached; a failing one is rechecked next time
        cache.parent.mkdir(parents=True, exist_ok=True)
        cache.write_text(json.dumps({"key": key, "result": result}, ensure_ascii=False, indent=1), encoding="utf-8")
    return {**result, "cached": False}, 0 if ok else 1
