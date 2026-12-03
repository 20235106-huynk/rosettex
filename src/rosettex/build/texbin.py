from dataclasses import dataclass
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

# TeX Live 2022+ ships LuaHBTeX/fontspec/LaTeX hook support required by rosettex's preambles
# and uses the historic tlnet-final archive layout expected by the overlay installer.
MIN_TL_YEAR = 2022


@dataclass(frozen=True)
class TexCandidate:
    bindir: Path
    source: str
    year: int | str | None  # TeX Live year (int), "miktex", or None


def rosettex_home() -> Path:
    return Path(os.environ.get("ROSETTEX_HOME") or "~/.rosettex").expanduser()


def toolchain_state() -> dict:
    p = rosettex_home() / "toolchain.json"
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def private_bindir() -> Path | None:
    """bin/<arch> of rosettex's own TinyTeX, only once `setup` completed."""
    st = toolchain_state()
    if st.get("tex") != "private" or st.get("state") != "complete":
        return None
    for d in sorted((rosettex_home() / "texlive" / "bin").glob("*")):
        if any((d / n).is_file() for n in ("lualatex", "lualatex.exe")):
            return d
    return None


def texbin_dir() -> tuple[Path | None, str]:
    """Where TeX binaries come from: ROSETTEX_TEXBIN → private TinyTeX → recorded `--tex system` → PATH."""
    d = os.environ.get("ROSETTEX_TEXBIN")
    if d:
        return Path(d).expanduser(), "ROSETTEX_TEXBIN"
    priv = private_bindir()
    if priv:
        return priv, "private"
    st = toolchain_state()
    if st.get("tex") == "system" and st.get("texbin") and Path(st["texbin"]).is_dir():
        return Path(st["texbin"]), "system"
    return None, "PATH"


def find_tex(name: str) -> str | None:
    base, _ = texbin_dir()
    if base is None:
        return shutil.which(name)
    for cand in (base / name, base / f"{name}.exe", base / f"{name}.bat"):
        if cand.is_file():
            return str(cand)
    return None


def tex_env(env: dict[str, str] | None = None, *, source: str | None = None) -> dict[str, str]:
    """Environment for TeX subprocesses: prepend rosettex's overlay tree to TEXMFAUXTREES when present,
    and redirect TEXMFVAR into ROSETTEX_HOME for non-private TeX so caches never land in ~/.texlive*."""
    out = dict(os.environ if env is None else env)
    home = rosettex_home()
    texmf = home / "texmf"
    if texmf.is_dir():
        cur = out.get("TEXMFAUXTREES", "")
        parts = [p for p in cur.split(",") if p]
        s = str(texmf)
        if s not in parts:
            out["TEXMFAUXTREES"] = f"{s},{cur}" if cur else f"{s},"
    src = source if source is not None else texbin_dir()[1]
    if src != "private":
        out["TEXMFVAR"] = str(home / "texmf-var")
        out["TEXMFCONFIG"] = str(home / "texmf-config")
    return out


def _lualatex_in(d: Path) -> Path | None:
    for n in ("lualatex", "lualatex.exe"):
        p = d / n
        if p.is_file():
            return p
    return None


def tex_year(lualatex: str | Path) -> int | str | None:
    """TeX Live year (int), 'miktex', or None from `lualatex --version`."""
    try:
        r = subprocess.run(
            [str(lualatex), "--version"],
            capture_output=True,
            text=True,
            stdin=subprocess.DEVNULL,
            env=tex_env(),
            timeout=15,
        )
    except (OSError, subprocess.SubprocessError):
        return None
    out = r.stdout or ""
    m = re.search(r"TeX Live (\d{4})", out)
    if m:
        return int(m.group(1))
    if "miktex" in out.lower():
        return "miktex"
    return None


def active_tl_year() -> int | None:
    """TeX Live year (>= MIN_TL_YEAR) of the active non-private TeX, or None."""
    _, source = texbin_dir()
    if source == "private":
        return None
    if source == "system":
        yr = toolchain_state().get("year")
        if isinstance(yr, int) and yr >= MIN_TL_YEAR:
            return yr
    lua = find_tex("lualatex")
    if not lua:
        return None
    yr = tex_year(lua)
    return yr if isinstance(yr, int) and yr >= MIN_TL_YEAR else None


def _known_off_path_dirs() -> list[Path]:
    dirs: list[Path] = []
    tinytex_roots = [Path.home() / ".TinyTeX", Path.home() / "Library" / "TinyTeX"]
    appdata = os.environ.get("APPDATA")
    if appdata:
        tinytex_roots.append(Path(appdata) / "TinyTeX")
    for root in tinytex_roots:
        bin_root = root / "bin"
        if bin_root.is_dir():
            dirs.extend(sorted(bin_root.glob("*")))

    tl_bases = [Path("/usr/local/texlive"), Path("/opt/texlive")]
    if sys.platform == "win32":
        tl_bases.append(Path("C:/texlive"))
    for base in tl_bases:
        if not base.is_dir():
            continue
        year_dirs = sorted(
            (d for d in base.iterdir() if d.is_dir() and d.name.isdigit()),
            key=lambda d: int(d.name),
            reverse=True,
        )
        for yd in year_dirs:
            bin_root = yd / "bin"
            if bin_root.is_dir():
                dirs.extend(sorted(bin_root.glob("*")))

    dirs.append(Path("/Library/TeX/texbin"))
    if sys.platform == "win32":
        localapp = os.environ.get("LOCALAPPDATA")
        if localapp:
            dirs.append(Path(localapp) / "Programs" / "MiKTeX" / "miktex" / "bin" / "x64")
        dirs.append(Path("C:/Program Files/MiKTeX/miktex/bin/x64"))
    return dirs


def discover_tex(include_private: bool = True) -> list[TexCandidate]:
    """Discover existing TeX installations in priority order:
    ROSETTEX_TEXBIN, private TinyTeX, recorded choice, PATH, then known off-PATH locations."""
    raw: list[tuple[Path, str]] = []
    env_bin = os.environ.get("ROSETTEX_TEXBIN")
    if env_bin:
        raw.append((Path(env_bin).expanduser(), "ROSETTEX_TEXBIN"))
    if include_private:
        priv = private_bindir()
        if priv:
            raw.append((priv, "private"))
    st = toolchain_state()
    if st.get("tex") == "system" and st.get("texbin"):
        raw.append((Path(st["texbin"]), "recorded"))
    on_path = shutil.which("lualatex")
    if on_path:
        raw.append((Path(on_path).parent, "PATH"))
    for d in _known_off_path_dirs():
        raw.append((d, "discovered"))

    seen: set[Path] = set()
    out: list[TexCandidate] = []
    for d, src in raw:
        if not d.is_dir():
            continue
        lua = _lualatex_in(d)
        if not lua:
            continue
        resolved_dir = lua.resolve().parent
        if resolved_dir in seen:
            continue
        seen.add(resolved_dir)
        out.append(TexCandidate(bindir=resolved_dir, source=src, year=tex_year(lua)))
    return out


def pick_tex(candidates: list[TexCandidate]) -> TexCandidate | None:
    """Pick the best usable TeX candidate: explicit ROSETTEX_TEXBIN, else newest TeX Live >= MIN_TL_YEAR
    (ties broken by discovery order), else MiKTeX."""
    for c in candidates:
        if c.source == "ROSETTEX_TEXBIN":
            if c.year == "miktex" or (isinstance(c.year, int) and c.year >= MIN_TL_YEAR) or c.year is None:
                return c
    tl = [c for c in candidates if isinstance(c.year, int) and c.year >= MIN_TL_YEAR]
    if tl:
        return max(tl, key=lambda c: c.year)  # Python's max keeps the first item on ties
    for c in candidates:
        if c.year == "miktex":
            return c
    return None
