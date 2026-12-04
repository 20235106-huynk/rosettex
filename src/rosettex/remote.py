"""DOI resolution (OpenAlex with Crossref fallback) and generic URL download. Stdlib only."""
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import urllib.parse
import xml.etree.ElementTree as ET

from rosettex import arxiv
from rosettex.arxiv import ArxivError
from rosettex.unpack import kind

_DOI_URL = re.compile(r"^(?:https?://)?(?:www\.)?(?:dx\.)?doi\.org/(.+)$", re.I)
_DOI_PREFIX = re.compile(r"^doi:\s*(.+)$", re.I)
_DOI_BODY = re.compile(r"^10\.\d{4,9}/\S+$")
_ARXIV_DOI = re.compile(r"^(?:(?:https?://)?(?:www\.)?(?:dx\.)?doi\.org/|doi:\s*)?10\.48550/arxiv\.(.+)$", re.I)
_URL = re.compile(r"^https?://\S+$", re.I)
_HTML_START = re.compile(r"^\s*(?:<!doctype\s+html|<html\b|<\?xml[^>]*>\s*(?:<!doctype\s+html|<html\b))", re.I)
_HTML_TAG = re.compile(r"<(?:html|head|body)\b", re.I)
_TEX_MARK = re.compile(r"\\(?:document(?:class|style)|begin\s*\{document\})")


def parse_doi(arg: str) -> str | None:
    """'10.1109/...', 'doi:10....', 'https://doi.org/10....', 'dx.doi.org/10....' → canonical bare DOI or None."""
    s = arg.strip()
    m = _DOI_PREFIX.match(s)
    if m:
        cand = m.group(1).strip()
    else:
        m = _DOI_URL.match(s)
        if m:
            cand = urllib.parse.unquote(re.sub(r"[?#].*$", "", m.group(1)).rstrip("/"))
        else:
            cand = s
    return cand if _DOI_BODY.fullmatch(cand) else None


def is_url(arg: str) -> bool:
    return bool(_URL.match(arg.strip()))


def doi_stem(doi: str) -> str:
    return re.sub(r"[^A-Za-z0-9._-]+", "_", doi).strip("._") or "paper"


def _url_filename(url: str) -> str:
    path = urllib.parse.unquote(urllib.parse.urlsplit(url).path)
    parts = [p for p in path.split("/") if p]
    name = re.sub(r"[^A-Za-z0-9._-]+", "_", parts[-1]).strip("._") if parts else ""
    if not name:
        return "download"
    if len(name) > 80:
        p = Path(name)
        suf = p.suffix[:16]
        name = p.stem[: 80 - len(suf)] + suf
    return name


def url_stem(url: str) -> str:
    name = _url_filename(url)
    stem = Path(name).stem
    if stem.endswith(".tar"):
        stem = stem[:-4]
    return stem or "orig"


def _arxiv_from_str(val) -> tuple[str, int | None] | None:
    if not isinstance(val, str) or not val.strip():
        return None
    s = val.strip()
    m = _ARXIV_DOI.match(s)
    if m:
        return arxiv.parse(m.group(1))
    return arxiv.parse(s)


def _fetch_json(url: str) -> dict:
    with arxiv._request(url, headers={"Accept": "application/json"}) as r:
        raw = r.read()
    try:
        data = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, ValueError):
        raise ArxivError("network", f"{url}: invalid JSON response") from None
    if not isinstance(data, dict):
        raise ArxivError("network", f"{url}: unexpected JSON response")
    return data


def _resolve_openalex(doi: str) -> tuple[str, str, int | None] | tuple[str, list[str], str]:
    q = urllib.parse.quote(doi, safe="/:.-_~")
    data = _fetch_json(f"https://api.openalex.org/works/doi:{q}")
    ids = data.get("ids") if isinstance(data.get("ids"), dict) else {}
    hit = _arxiv_from_str(ids.get("arxiv"))
    if hit:
        return ("arxiv", hit[0], hit[1])
    locs = [
        loc
        for loc in [data.get("best_oa_location"), *(data.get("locations") or []), data.get("primary_location")]
        if isinstance(loc, dict)
    ]
    for loc in locs:
        for key in ("landing_page_url", "pdf_url", "doi"):
            hit = _arxiv_from_str(loc.get(key))
            if hit:
                return ("arxiv", hit[0], hit[1])
    prim = data.get("primary_location") if isinstance(data.get("primary_location"), dict) else {}
    landing = prim.get("landing_page_url") or f"https://doi.org/{doi}"
    best = data.get("best_oa_location") if isinstance(data.get("best_oa_location"), dict) else None
    urls: list[str] = []
    if best and best.get("pdf_url"):
        urls.append(best["pdf_url"])
        landing = best.get("landing_page_url") or landing
    for loc in data.get("locations") or []:
        if isinstance(loc, dict) and loc.get("is_oa") and loc.get("pdf_url"):
            if loc["pdf_url"] not in urls:
                urls.append(loc["pdf_url"])
    if urls:
        return ("urls", urls, landing)
    raise ArxivError(
        "no_open_access",
        f"no open-access copy found for DOI {doi}; open {landing} in a browser, download the PDF or source, and pass the local path",
    )


def _resolve_crossref(doi: str) -> tuple[str, str, int | None] | tuple[str, list[str], str]:
    q = urllib.parse.quote(doi, safe="/:.-_~")
    data = _fetch_json(f"https://api.crossref.org/works/{q}")
    msg = data.get("message") if isinstance(data.get("message"), dict) else {}
    landing = msg.get("URL") or f"https://doi.org/{doi}"
    rel = msg.get("relation") if isinstance(msg.get("relation"), dict) else {}
    for item in rel.get("has-preprint") or []:
        if isinstance(item, dict):
            hit = _arxiv_from_str(item.get("id"))
            if hit:
                return ("arxiv", hit[0], hit[1])
    urls: list[str] = []
    for lnk in msg.get("link") or []:
        if isinstance(lnk, dict) and (lnk.get("content-type") or "").lower() == "application/pdf" and lnk.get("URL"):
            if lnk["URL"] not in urls:
                urls.append(lnk["URL"])
    if urls:
        return ("urls", urls, landing)
    raise ArxivError(
        "no_open_access",
        f"no open-access copy found for DOI {doi}; open {landing} in a browser, download the PDF or source, and pass the local path",
    )


def resolve_doi(doi: str) -> tuple[str, str, int | None] | tuple[str, list[str], str]:
    """Resolve a DOI → ('arxiv', id, ver) or ('urls', [pdf_url, ...], landing). Raises ArxivError on failure."""
    hit = _arxiv_from_str(doi)
    if hit:
        return ("arxiv", hit[0], hit[1])
    try:
        return _resolve_openalex(doi)
    except ArxivError as exc:
        if exc.code == "no_open_access":
            raise
        oa_err = exc
    try:
        return _resolve_crossref(doi)
    except ArxivError as exc:
        if exc.code == "not_found" and oa_err.code == "not_found":
            raise ArxivError("not_found", f"DOI not found: {doi}") from None
        raise


def _looks_like_html(path: Path) -> bool:
    with open(path, "rb") as fh:
        head = fh.read(4096).decode("utf-8", errors="ignore").lstrip("\ufeff")
    if _HTML_START.search(head):
        return True
    return bool(_HTML_TAG.search(head)) and not bool(_TEX_MARK.search(head))


class _CitationMetaParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.pdf_url: str | None = None
        self.xml_url: str | None = None

    def handle_starttag(self, tag, attrs):
        if tag.lower() != "meta":
            return
        d = {k.lower(): (v or "") for k, v in attrs}
        name = d.get("name", "").strip().lower()
        content = d.get("content", "").strip()
        if not content:
            return
        if name == "citation_pdf_url" and not self.pdf_url:
            self.pdf_url = content
        elif name == "citation_xml_url" and not self.xml_url:
            self.xml_url = content


def _citation_urls(path: Path, page_url: str) -> tuple[str | None, str | None]:
    with open(path, "rb") as fh:
        text = fh.read(262144).decode("utf-8", errors="ignore")
    p = _CitationMetaParser()
    p.feed(text)
    pdf_u = urllib.parse.urljoin(page_url, p.pdf_url) if p.pdf_url else None
    xml_u = urllib.parse.urljoin(page_url, p.xml_url) if p.xml_url else None
    return pdf_u, xml_u


def _require_http(url: str) -> None:
    scheme = urllib.parse.urlsplit(url).scheme.lower()
    if scheme not in ("http", "https"):
        raise ArxivError("not_a_file", f"refused non-http(s) URL: {url}")


def download_url(url: str, dl: Path, meta_out: dict[str, str] | None = None) -> tuple[Path, str]:
    """Download url into dl/<safe name>. Follows one <meta name='citation_pdf_url'> if HTML; else raises not_a_file."""
    _require_http(url)
    dl.mkdir(parents=True, exist_ok=True)
    path = arxiv.download(url, dl / _url_filename(url))
    if kind(path) == "text" and _looks_like_html(path):
        pdf_url, xml_url = _citation_urls(path, url)
        path.unlink(missing_ok=True)
        if xml_url and meta_out is not None:
            meta_out["citation_xml_url"] = xml_url
        if not pdf_url or pdf_url == url:
            raise ArxivError(
                "not_a_file",
                f"this link is a web page, not a PDF or source archive ({url}); give the direct PDF/source link or the DOI",
            )
        _require_http(pdf_url)
        path = arxiv.download(pdf_url, dl / _url_filename(pdf_url))
        if kind(path) == "text" and _looks_like_html(path):
            path.unlink(missing_ok=True)
            raise ArxivError(
                "not_a_file",
                f"this link is a web page, not a PDF or source archive ({pdf_url}); give the direct PDF/source link or the DOI",
            )
        return path, pdf_url
    return path, url


def _ltag(tag: str) -> str:
    return tag.rsplit("}", 1)[-1] if "}" in tag else tag


def _is_valid_jats(data: bytes) -> bool:
    if len(data) < 200:
        return False
    head = data[:500].lstrip().lower()
    if head.startswith((b"<!doctype html", b"<html")):
        return False
    try:
        root = ET.fromstring(data)
    except ET.ParseError:
        return False
    if _ltag(root.tag) not in ("article", "pmc-articleset"):
        return False
    return any(_ltag(el.tag) == "body" for el in root.iter())


def _download_jats(url: str, dest: Path) -> bool:
    _require_http(url)
    with arxiv._request(url, headers={"Accept": "application/xml, text/xml;q=0.9, */*;q=0.1"}) as r:
        raw = r.read()
    if not _is_valid_jats(raw):
        return False
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.with_name(dest.name + ".part")
    tmp.write_bytes(raw)
    tmp.replace(dest)
    return True


def fetch_jats(doi: str | None, dest: Path, xml_url: str | None = None) -> dict[str, str] | None:
    """Best-effort JATS XML download (Europe PMC by DOI, then free citation_xml_url). Never raises."""
    if doi:
        try:
            q = urllib.parse.quote(f'DOI:"{doi}"')
            search_url = f"https://www.ebi.ac.uk/europepmc/webservices/rest/search?query={q}&format=json&resultType=core"
            data = _fetch_json(search_url)
            results = (data.get("resultList") or {}).get("result") or []
            pmcids = [r["pmcid"] for r in results if isinstance(r, dict) and isinstance(r.get("pmcid"), str) and r["pmcid"]]
            for pmcid in pmcids:
                epmc_url = f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML"
                try:
                    if _download_jats(epmc_url, dest):
                        return {"url": epmc_url, "source": "europepmc"}
                except Exception:
                    continue
        except Exception:
            pass
    if xml_url:
        try:
            if _download_jats(xml_url, dest):
                return {"url": xml_url, "source": "citation_xml_url"}
        except Exception:
            pass
    return None
