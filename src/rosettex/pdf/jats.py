"""Optional JATS XML oracle for the PDF route (stdlib only).

Refines block grouping, splits, kinds, false-positive demotions, and leaked
inline-math seeding before segment placeholder/text assembly. Never copies JATS
text into segments: all segment text and glyph boxes still come from the PDF.
"""

from __future__ import annotations

import copy
import difflib
import re
import statistics as st
import unicodedata
import xml.etree.ElementTree as ET
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable

from rosettex.pdf.extract import normalise

TITLE_MIN = 0.80
BODY_MIN = 0.70

_WS_RE = re.compile(r"\s+")
_WORD_RE = re.compile(r"[a-z0-9]+")
_LEAD_NUM_RE = re.compile(r"^(?:[A-Z]?\d+(?:\.\d+)*\.?\s+|[IVXLCDM]+\.\s+)", re.I)
_TRANSLATED_KINDS = frozenset({"title", "heading", "paragraph", "caption", "footnote"})
_FIG_TAB_LABEL_RE = re.compile(
    r"^\s*(?:Supplementary\s+)?(?:Figure|Fig\.?|Table|Tab\.?|Panel|Scheme|Chart|Box)\s*[A-Z]?\d*[a-z]?\s*[:.\-–—]?\s*$",
    re.I,
)
_PANEL_LABEL_RE = re.compile(r"^(?:[a-z]\s+\S|\S.*\s+[a-z])$")
_LONG_ALPHA_RE = re.compile(r"[A-Za-z]{3,}")


def _ltag(tag: str) -> str:
    return tag.rsplit("}", 1)[-1] if "}" in tag else tag


def _norm_text(s: str) -> str:
    s = unicodedata.normalize("NFKC", s or "")
    s = s.replace("\u2212", "-").replace("\u2013", "-").replace("\u2014", "-").replace("\u00ad", "")
    return _WS_RE.sub(" ", s).strip().lower()


def _norm_words(s: str) -> list[str]:
    return _WORD_RE.findall(_norm_text(s))


def _norm_formula(s: str) -> str:
    s = unicodedata.normalize("NFKC", s or "")
    s = s.replace("\u2212", "-").replace("\u2013", "-").replace("\u2014", "-").replace("\u00a0", " ")
    s = re.sub(r"\\[a-zA-Z]+", "", s)
    s = re.sub(r"[{}\s$]", "", s)
    return s.strip().lower()


def _r2(val: float) -> float:
    return round(float(val), 2)


def _char_end_i(c: dict[str, Any]) -> int:
    return int(c.get("end_i", c["i"] + 1))


def _coalesce_ranges(ranges: list[tuple[int, int]]) -> list[list[int]]:
    if not ranges:
        return []
    sr = sorted(ranges)
    out: list[list[int]] = [[sr[0][0], sr[0][1]]]
    for s, e in sr[1:]:
        if s <= out[-1][1]:
            out[-1][1] = max(out[-1][1], e)
        else:
            out.append([s, e])
    return out


def _assign_chars_to_lines(
    bchars: list[dict[str, Any]], lines: list[list[float]]
) -> list[list[dict[str, Any]]]:
    if not lines or not bchars:
        return [[] for _ in lines]
    buckets: list[list[dict[str, Any]]] = [[] for _ in lines]
    centers = [0.5 * (ln[1] + ln[3]) for ln in lines]
    for c in bchars:
        cy = 0.5 * (c["bbox"][1] + c["bbox"][3])
        best = min(range(len(lines)), key=lambda i: abs(cy - centers[i]))
        buckets[best].append(c)
    for bkt in buckets:
        bkt.sort(key=lambda c: (c["bbox"][0], c["i"]))
    return buckets


@dataclass
class _JatsUnit:
    kind: str  # title | heading | paragraph | caption | footnote
    text: str
    prose_text: str
    section: str = "body"  # front | abstract | body | back | table_foot | author_notes
    formulas: list[str] = field(default_factory=list)


def _extract_formula_text(el: ET.Element) -> str:
    for tag in ("math", "tex-math"):
        for sub in el.iter():
            if _ltag(sub.tag) == tag:
                txt = " ".join("".join(sub.itertext()).split())
                if txt:
                    return txt
    return " ".join("".join(el.itertext()).split())


def _extract_p_parts(
    p_el: ET.Element, embedded: list[_JatsUnit], section: str
) -> tuple[str, str, list[str]]:
    full_chunks: list[str] = []
    prose_chunks: list[str] = []
    formulas: list[str] = []

    def walk(node: ET.Element) -> None:
        if node.text:
            full_chunks.append(node.text)
            prose_chunks.append(node.text)
        for child in node:
            ct = _ltag(child.tag)
            if ct == "inline-formula":
                ftxt = _extract_formula_text(child)
                if ftxt:
                    formulas.append(ftxt)
                    full_chunks.append(f" {ftxt} ")
                prose_chunks.append(" ")
            elif ct == "disp-formula":
                prose_chunks.append(" ")
            elif ct in ("fig", "table-wrap"):
                _collect_float(child, embedded, section)
                prose_chunks.append(" ")
            elif ct == "fn":
                ftxt = " ".join("".join(child.itertext()).split())
                if ftxt:
                    embedded.append(_JatsUnit("footnote", ftxt, ftxt, section))
                prose_chunks.append(" ")
            elif ct in ("table", "graphic", "media", "alternatives"):
                if ct == "alternatives":
                    walk(child)
            else:
                walk(child)
            if child.tail:
                full_chunks.append(child.tail)
                prose_chunks.append(child.tail)

    walk(p_el)
    return (
        _WS_RE.sub(" ", "".join(full_chunks)).strip(),
        _WS_RE.sub(" ", "".join(prose_chunks)).strip(),
        formulas,
    )


def _collect_float(el: ET.Element, units: list[_JatsUnit], section: str) -> None:
    lbl_el = next((c for c in el if _ltag(c.tag) == "label"), None)
    lbl = " ".join("".join(lbl_el.itertext()).split()) if lbl_el is not None else ""
    cap_el = next((c for c in el if _ltag(c.tag) == "caption"), None)
    cap_parts: list[str] = [lbl] if lbl else []
    cap_prose: list[str] = [lbl] if lbl else []
    cap_forms: list[str] = []
    if cap_el is not None:
        for ch in cap_el:
            if _ltag(ch.tag) in ("title", "p"):
                f, pr, forms = _extract_p_parts(ch, units, section)
                if f:
                    cap_parts.append(f)
                if pr:
                    cap_prose.append(pr)
                cap_forms.extend(forms)
    full = _WS_RE.sub(" ", " ".join(cap_parts)).strip()
    prose = _WS_RE.sub(" ", " ".join(cap_prose)).strip()
    if full and len(_norm_words(full)) >= 2:
        units.append(_JatsUnit("caption", full, prose, section, cap_forms))

    for ch in el:
        if _ltag(ch.tag) == "table-wrap-foot":
            for sub in ch:
                st_tag = _ltag(sub.tag)
                if st_tag in ("fn", "p"):
                    txt = " ".join("".join(sub.itertext()).split())
                    if txt:
                        units.append(_JatsUnit("footnote", txt, txt, "table_foot"))
                elif st_tag == "fn-group":
                    for fn in sub:
                        if _ltag(fn.tag) == "fn":
                            txt = " ".join("".join(fn.itertext()).split())
                            if txt:
                                units.append(_JatsUnit("footnote", txt, txt, "table_foot"))


def _walk_container(el: ET.Element, units: list[_JatsUnit], section: str) -> None:
    for ch in el:
        ct = _ltag(ch.tag)
        if ct == "title":
            txt = _WS_RE.sub(" ", "".join(ch.itertext())).strip()
            if txt:
                units.append(_JatsUnit("heading", txt, txt, section))
        elif ct == "sec":
            _walk_container(ch, units, section)
        elif ct == "p":
            embedded: list[_JatsUnit] = []
            full, prose, forms = _extract_p_parts(ch, embedded, section)
            if full and _norm_words(full):
                units.append(_JatsUnit("paragraph", full, prose, section, forms))
            units.extend(embedded)
        elif ct in ("fig", "table-wrap"):
            _collect_float(ch, units, section)
        elif ct in ("fig-group", "boxed-text", "list", "list-item", "app", "app-group", "ack", "notes", "statement"):
            _walk_container(ch, units, section)
        elif ct == "fn-group":
            for sub in ch:
                if _ltag(sub.tag) == "fn":
                    txt = " ".join("".join(sub.itertext()).split())
                    if txt:
                        units.append(_JatsUnit("footnote", txt, txt, section))
        elif ct == "fn":
            txt = " ".join("".join(ch.itertext()).split())
            if txt:
                units.append(_JatsUnit("footnote", txt, txt, section))
        elif ct in ("ref-list", "disp-formula", "disp-formula-group", "supplementary-material"):
            continue


def _parse_jats(xml_path: Path) -> tuple[list[_JatsUnit], set[str], list[str]]:
    """Parse main article (<front>/<body>/<back>/<floats-group> only; ignores <sub-article>).

    Returns (units, float_cells, float_blobs) where float_cells/float_blobs hold normalized
    non-caption text from <table-wrap> and <fig> (e.g. table headers/cells, float labels).
    """
    root = ET.parse(xml_path).getroot()
    if _ltag(root.tag) == "pmc-articleset":
        art = next((c for c in root if _ltag(c.tag) == "article"), None)
        if art is not None:
            root = art
    if _ltag(root.tag) != "article":
        return [], set(), []
    units: list[_JatsUnit] = []
    float_cells: set[str] = set()
    float_blobs: list[str] = []

    front = next((c for c in root if _ltag(c.tag) == "front"), None)
    if front is not None:
        am = next((c for c in front if _ltag(c.tag) == "article-meta"), None)
        if am is not None:
            tg = next((c for c in am if _ltag(c.tag) == "title-group"), None)
            if tg is not None:
                at = next((c for c in tg if _ltag(c.tag) == "article-title"), None)
                if at is not None:
                    txt = _WS_RE.sub(" ", "".join(at.itertext())).strip()
                    if txt:
                        units.append(_JatsUnit("title", txt, txt, "front"))
            for ab in am:
                if _ltag(ab.tag) == "abstract":
                    _walk_container(ab, units, "abstract")
            an = next((c for c in am if _ltag(c.tag) == "author-notes"), None)
            if an is not None:
                for sub in an:
                    if _ltag(sub.tag) == "fn":
                        txt = " ".join("".join(sub.itertext()).split())
                        if txt:
                            units.append(_JatsUnit("footnote", txt, txt, "author_notes"))

    for tag, sec in (("body", "body"), ("back", "back"), ("floats-group", "body")):
        node = next((c for c in root if _ltag(c.tag) == tag), None)
        if node is not None:
            _walk_container(node, units, sec)
            for el in node.iter():
                et = _ltag(el.tag)
                if et in ("table-wrap", "fig"):
                    parts: list[str] = []
                    for sub in el.iter():
                        st_tag = _ltag(sub.tag)
                        if st_tag in ("th", "td", "label"):
                            ct = _norm_text("".join(sub.itertext()))
                            if ct:
                                float_cells.add(ct)
                                parts.append(ct)
                    if parts:
                        float_blobs.append(" " + " ".join(parts) + " ")
    return units, float_cells, float_blobs


def _is_non_prose_heading(text: str, float_cells: set[str], float_blobs: list[str]) -> bool:
    """True only for clear non-prose headings: bare numbers/letters, figure/table/panel labels, or JATS table/fig cells."""
    t = text.strip()
    if not t:
        return True
    if _FIG_TAB_LABEL_RE.match(t):
        return True
    words = _norm_words(t)
    if not words or not _LONG_ALPHA_RE.search(t):
        return True
    if len(words) <= 6 and _PANEL_LABEL_RE.match(t):
        return True
    nt = _norm_text(t)
    if len(nt) >= 2 and nt in float_cells:
        return True
    # Match normalized word sequence against JATS table/fig cell blobs (handles merged header cells and '.' vs '-')
    w_str = " ".join(words)
    if len(w_str) >= 4:
        for blob in float_blobs:
            b_words = " ".join(_norm_words(blob))
            if f" {w_str} " in f" {b_words} ":
                return True
    return False


def _shingles(words: list[str], k: int = 4) -> set[tuple[str, ...]]:
    if len(words) < k:
        return {tuple(words)} if words else set()
    return {tuple(words[i : i + k]) for i in range(len(words) - k + 1)}


def _heading_match(j_txt: str, s_txt: str) -> float:
    a = _LEAD_NUM_RE.sub("", _norm_text(j_txt)).strip(" .:-–—")
    b = _LEAD_NUM_RE.sub("", _norm_text(s_txt)).strip(" .:-–—")
    if not a or not b:
        return 0.0
    return 1.0 if a == b else difflib.SequenceMatcher(None, a, b).ratio()


def _unit_overlap(
    j_words: list[str],
    s_words: list[str],
    j_sh4: set[tuple[str, ...]],
    s_sh4: set[tuple[str, ...]],
) -> float:
    if not j_words or not s_words:
        return 0.0
    min_len = min(len(j_words), len(s_words))
    inter = sum((Counter(j_words) & Counter(s_words)).values())
    word_ov = inter / min_len
    if word_ov < 0.45:
        return 0.0
    if min_len >= 5 and j_sh4 and s_sh4:
        sh_ov = len(j_sh4 & s_sh4) / min(len(j_sh4), len(s_sh4))
        if sh_ov < 0.30:
            return 0.0
        return 0.4 * word_ov + 0.6 * sh_ov
    return difflib.SequenceMatcher(None, j_words, s_words).ratio()


def _group_text(grp: list[dict[str, Any]]) -> str:
    parts: list[str] = []
    for b in grp:
        t = (b.get("text") or "").strip()
        if not t:
            continue
        if parts and parts[-1].endswith("-") and t[0].islower():
            parts[-1] = parts[-1][:-1] + t
        else:
            parts.append(t)
    return " ".join(parts)


def _check_match(
    units: list[_JatsUnit], layout: dict[str, Any], seg_groups: list[list[dict[str, Any]]]
) -> tuple[float, float]:
    """Return (title_similarity, body_word_overlap) against the PDF layout."""
    title_unit = next((u for u in units if u.kind == "title"), None)
    title_sim = 0.0
    if title_unit:
        jt = _norm_text(title_unit.text)
        p0_blocks = [b for b in layout.get("blocks") or [] if b.get("page") == 0]
        cands: list[str] = []
        title_blks = [b["text"] for b in p0_blocks if b.get("kind") == "title"]
        if title_blks:
            cands.append(" ".join(title_blks))
        for b in p0_blocks:
            cands.append(b.get("text") or "")
        for cand in cands:
            ct = _norm_text(cand)
            if not ct:
                continue
            if len(jt) >= 15 and jt in ct:
                title_sim = 1.0
                break
            r = difflib.SequenceMatcher(None, jt, ct).ratio()
            if r > title_sim:
                title_sim = r

    gt_words: Counter[str] = Counter()
    for u in units:
        if u.section in ("front", "abstract", "body", "back") and u.kind != "footnote":
            gt_words.update(_norm_words(u.prose_text))
    pdf_words: Counter[str] = Counter()
    for grp in seg_groups:
        pdf_words.update(_norm_words(_group_text(grp)))
    gt_total = sum(gt_words.values())
    body_ov = sum((gt_words & pdf_words).values()) / gt_total if gt_total else 0.0
    return title_sim, body_ov


def _align_all(
    units: list[_JatsUnit], groups: list[list[dict[str, Any]]]
) -> tuple[dict[int, list[int]], dict[int, list[int]]]:
    u_words = [_norm_words(u.text) for u in units]
    u_sh4 = [_shingles(w, 4) for w in u_words]
    g_texts = [_group_text(g) for g in groups]
    g_words = [_norm_words(t) for t in g_texts]
    g_sh4 = [_shingles(w, 4) for w in g_words]

    u_to_g: dict[int, list[int]] = {i: [] for i in range(len(units))}
    g_to_u: dict[int, list[int]] = {i: [] for i in range(len(groups))}

    for ui, u in enumerate(units):
        if u.kind in ("heading", "title"):
            best_gi, best_sc = -1, 0.0
            for gi in range(len(groups)):
                if len(g_words[gi]) > max(30, len(u_words[ui]) * 4):
                    continue
                r = _heading_match(u.text, g_texts[gi])
                if r > best_sc:
                    best_sc, best_gi = r, gi
            if best_gi >= 0 and best_sc >= 0.78:
                u_to_g[ui].append(best_gi)
                g_to_u[best_gi].append(ui)
            else:
                h_norm = _LEAD_NUM_RE.sub("", _norm_text(u.text)).strip(" .:-–—")
                if len(h_norm) >= 5:
                    for gi, gtxt in enumerate(g_texts):
                        gn = _norm_text(gtxt)
                        if gn.startswith(h_norm + " ") or (" " + h_norm + " ") in gn:
                            u_to_g[ui].append(gi)
                            g_to_u[gi].append(ui)
                            break

    for ui, u in enumerate(units):
        if u.kind in ("heading", "title") or len(u_words[ui]) < 3:
            continue
        for gi in range(len(groups)):
            if len(g_words[gi]) < 3:
                continue
            ov = _unit_overlap(u_words[ui], g_words[gi], u_sh4[ui], g_sh4[gi])
            if ov >= 0.45:
                if min(len(u_words[ui]), len(g_words[gi])) < 5 and ov < 0.78:
                    continue
                u_to_g[ui].append(gi)
                g_to_u[gi].append(ui)

    return u_to_g, g_to_u


def _find_split_line(line_texts: list[str], target_text: str) -> int | None:
    """Return line index >= 1 where target_text starts, or None."""
    t_words = _norm_words(target_text)
    if len(t_words) < 2:
        return None
    k = min(4, len(t_words))
    # Build word stream with line index for each word
    w_stream: list[tuple[str, int]] = []
    line_start_widx: dict[int, int] = {}
    for li, lt in enumerate(line_texts):
        ws = _norm_words(lt)
        if ws:
            line_start_widx[len(w_stream)] = li
            for w in ws:
                w_stream.append((w, li))
    if len(w_stream) < k + 1:
        return None
    for n_match in (k, 3) if k > 3 else (k,):
        needle = t_words[:n_match]
        for i in range(1, len(w_stream) - n_match + 1):
            if [w_stream[j][0] for j in range(i, i + n_match)] == needle:
                li = w_stream[i][1]
                # Require match at the start of line li (or within first 2 words, e.g. after section number)
                if li >= 1 and (i in line_start_widx or (i - 1) in line_start_widx):
                    return li
    return None


def _split_block_at_lines(
    blk: dict[str, Any],
    cut_lines: list[int],
    block_chars: dict[str, list[dict[str, Any]]],
    layout: dict[str, Any],
) -> list[dict[str, Any]] | None:
    """Split blk cleanly at sorted line indices, partitioning chars (R4) and updating layout['blocks']."""
    bchars = block_chars.get(blk["id"], [])
    lines = blk.get("lines") or []
    if not bchars or len(lines) < 2:
        return None
    line_cs = _assign_chars_to_lines(bchars, lines)
    bounds = [0, *cut_lines, len(lines)]
    chunks: list[tuple[list[dict[str, Any]], list[list[float]]]] = []
    for a, b in zip(bounds, bounds[1:]):
        sub_cs = [c for lcs in line_cs[a:b] for c in lcs]
        sub_lns = lines[a:b]
        if not sub_cs or not sub_lns:
            return None
        chunks.append((sub_cs, sub_lns))

    sub_blocks: list[dict[str, Any]] = []
    del block_chars[blk["id"]]
    for idx, (sub_cs, sub_lns) in enumerate(chunks):
        sub_id = f"{blk['id']}_j{idx + 1}"
        for c in sub_cs:
            c["block"] = sub_id
        block_chars[sub_id] = sub_cs
        sub_blocks.append(
            {
                "id": sub_id,
                "page": blk["page"],
                "bbox": [
                    _r2(min(c["bbox"][0] for c in sub_cs)),
                    _r2(min(c["bbox"][1] for c in sub_cs)),
                    _r2(max(c["bbox"][2] for c in sub_cs)),
                    _r2(max(c["bbox"][3] for c in sub_cs)),
                ],
                "lines": sub_lns,
                "chars": _coalesce_ranges([(c["i"], _char_end_i(c)) for c in sub_cs]),
                "text": normalise(sub_cs),
                "font": Counter(c["font"] for c in sub_cs).most_common(1)[0][0],
                "size": _r2(float(st.median(c["size"] for c in sub_cs))),
                "bold": (sum(1 for c in sub_cs if c["bold"]) / len(sub_cs)) >= 0.65,
                "italic": (sum(1 for c in sub_cs if c["italic"]) / len(sub_cs)) >= 0.65,
                "color": list(Counter(tuple(c["color"]) for c in sub_cs).most_common(1)[0][0]),
                "align": blk["align"],
                "column": blk["column"],
                "order": blk["order"],
                "kind": blk["kind"],
                "confidence": blk["confidence"],
                "translate": True,
                "segment": None,
                "box": None,
            }
        )

    blocks = layout["blocks"]
    pos = next((i for i, x in enumerate(blocks) if x["id"] == blk["id"]), None)
    if pos is None:
        return None
    blocks[pos : pos + 1] = sub_blocks
    for i, x in enumerate(blocks):
        x["order"] = i
    return sub_blocks


def _seed_leaked_formulas(
    grp: list[dict[str, Any]],
    formulas: list[str],
    block_chars: dict[str, list[dict[str, Any]]],
    absorbed_math_chars: set[tuple[int, int]],
) -> None:
    """Seed PDF glyph indices matching JATS <inline-formula> spans into absorbed_math_chars."""
    if not formulas:
        return
    # Build per-line glyph strings with offset->char mapping
    line_records: list[tuple[int, str, list[dict[str, Any] | None]]] = []
    for blk in grp:
        pg = blk["page"]
        bchars = block_chars.get(blk["id"], [])
        if not bchars:
            continue
        for lcs in _assign_chars_to_lines(bchars, blk["lines"]):
            if not lcs:
                continue
            chars_out: list[str] = []
            cmap_c: list[dict[str, Any] | None] = []
            for idx, c in enumerate(lcs):
                if idx > 0:
                    sz = max(lcs[idx - 1]["size"], c["size"])
                    if c["bbox"][0] - lcs[idx - 1]["bbox"][2] > 0.17 * sz:
                        chars_out.append(" ")
                        cmap_c.append(None)
                u = c.get("u") or ""
                for ch in u:
                    chars_out.append(ch)
                    cmap_c.append(c)
            line_records.append((pg, "".join(chars_out), cmap_c))

    for f in formulas:
        nf = _norm_formula(f)
        if not nf:
            continue
        # Skip bare single ASCII alnum to avoid wrapping prose letters
        if len(nf) < 2 and nf.isascii() and nf.isalnum():
            continue
        parts: list[str] = []
        for ch in f.strip():
            if ch.isspace():
                parts.append(r"\s*")
            elif ch in ("-", "\u2212", "\u2013"):
                parts.append(r"[-−–]")
            else:
                parts.append(re.escape(ch))
        if not parts:
            continue
        pat_str = "".join(parts)
        if f.strip()[0].isascii() and f.strip()[0].isalnum():
            pat_str = r"(?<![A-Za-z0-9])" + pat_str
        if f.strip()[-1].isascii() and f.strip()[-1].isalnum():
            pat_str = pat_str + r"(?![A-Za-z0-9])"
        pat = re.compile(pat_str)

        for pg, ltxt, cmap_c in line_records:
            m = pat.search(ltxt)
            if not m:
                continue
            matched_cs = [cmap_c[pos] for pos in range(m.start(), m.end()) if cmap_c[pos] is not None]
            if matched_cs and not all((pg, c["i"]) in absorbed_math_chars for c in matched_cs):
                for c in matched_cs:
                    absorbed_math_chars.add((pg, c["i"]))
                break


def _run_passes(
    units: list[_JatsUnit],
    float_cells: set[str],
    float_blobs: list[str],
    layout: dict[str, Any],
    seg_groups: list[list[dict[str, Any]]],
    block_chars: dict[str, list[dict[str, Any]]],
    kept: list[dict[str, str]],
    absorbed_math_chars: set[tuple[int, int]],
    recompute_boxes: Callable[[dict[str, Any], list[dict[str, str]]], None],
) -> list[list[dict[str, Any]]]:
    layout_mutated = False

    # Pass 1: Split merged seg_groups (multi-block or multi-line single-block)
    _, g_to_u = _align_all(units, seg_groups)
    after_split: list[list[dict[str, Any]]] = []
    for gi, grp in enumerate(seg_groups):
        uis = sorted(set(g_to_u[gi]))
        targets = [ui for ui in uis if units[ui].kind in ("paragraph", "heading", "caption")]
        if len(targets) < 2:
            after_split.append(grp)
            continue

        if len(grp) >= 2:
            # Split between blocks if subsequent targets begin at block boundaries
            blk_cuts: list[tuple[int, int]] = []
            for ui in targets[1:]:
                tw = _norm_words(units[ui].text)[:3]
                if len(tw) < 2:
                    continue
                for bi in range(1, len(grp)):
                    bw = _norm_words(grp[bi].get("text") or "")[: len(tw) + 2]
                    if len(bw) >= len(tw) and any(bw[k : k + len(tw)] == tw for k in range(min(3, len(bw) - len(tw) + 1))):
                        blk_cuts.append((bi, ui))
                        break
            if blk_cuts:
                blk_cuts.sort(key=lambda x: x[0])
                seen_b: set[int] = set()
                clean_b = [(bi, ui) for bi, ui in blk_cuts if not (bi in seen_b or seen_b.add(bi))]
                bounds = [0, *(bi for bi, _ in clean_b), len(grp)]
                kinds = [units[targets[0]].kind, *(units[ui].kind for _, ui in clean_b)]
                for idx in range(len(bounds) - 1):
                    sub_g = grp[bounds[idx] : bounds[idx + 1]]
                    if sub_g:
                        if kinds[idx] in _TRANSLATED_KINDS:
                            for b in sub_g:
                                b["kind"] = kinds[idx]
                        after_split.append(sub_g)
                continue

        if len(grp) == 1 and len(grp[0].get("lines") or []) >= 2:
            blk = grp[0]
            bchars = block_chars.get(blk["id"], [])
            line_cs = _assign_chars_to_lines(bchars, blk["lines"])
            line_texts = [normalise(lcs) for lcs in line_cs]
            line_cuts: list[tuple[int, int]] = []
            for ui in targets[1:]:
                li = _find_split_line(line_texts, units[ui].text)
                if li is not None and 1 <= li < len(line_texts):
                    line_cuts.append((li, ui))
            if line_cuts:
                line_cuts.sort(key=lambda x: x[0])
                seen_l: set[int] = set()
                clean_l = [(li, ui) for li, ui in line_cuts if not (li in seen_l or seen_l.add(li))]
                sub_blks = _split_block_at_lines(blk, [li for li, _ in clean_l], block_chars, layout)
                if sub_blks and len(sub_blks) >= 2:
                    kinds = [units[targets[0]].kind, *(units[ui].kind for _, ui in clean_l)]
                    for sb, knd in zip(sub_blks, kinds):
                        if knd in _TRANSLATED_KINDS:
                            sb["kind"] = knd
                        after_split.append([sb])
                    layout_mutated = True
                    continue

        after_split.append(grp)

    # Pass 2: Join split seg_groups belonging to the same JATS paragraph
    u_to_g, g_to_u = _align_all(units, after_split)
    consumed: set[int] = set()
    join_at: dict[int, list[int]] = {}
    for ui, u in enumerate(units):
        if u.kind != "paragraph":
            continue
        gis = sorted(set(u_to_g[ui]))
        if len(gis) < 2:
            continue
        eligible = [
            gi
            for gi in gis
            if gi not in consumed and all(units[x].kind == "paragraph" and x == ui for x in g_to_u[gi])
        ]
        if len(eligible) < 2:
            continue
        # Partition into safe runs (<= 1 page jump, no intervening different JATS paragraph)
        runs: list[list[int]] = [[eligible[0]]]
        for gi in eligible[1:]:
            prev_gi = runs[-1][-1]
            page_gap = after_split[gi][0]["page"] - after_split[prev_gi][-1]["page"]
            has_other_para = any(
                any(units[x].kind == "paragraph" and x != ui for x in g_to_u[mid])
                for mid in range(prev_gi + 1, gi)
            )
            if 0 <= page_gap <= 1 and not has_other_para:
                runs[-1].append(gi)
            else:
                runs.append([gi])
        for run in runs:
            if len(run) >= 2:
                join_at[run[0]] = run
                consumed.update(run)

    after_join: list[list[dict[str, Any]]] = []
    for gi, grp in enumerate(after_split):
        if gi in join_at:
            joined = [b for k in join_at[gi] for b in after_split[k]]
            for b in joined:
                b["kind"] = "paragraph"
            after_join.append(joined)
        elif gi not in consumed:
            after_join.append(grp)

    # Pass 3: Fix kinds, demote unaligned footnote/non-prose heading FPs, seed leaked inline formulas
    _, g_to_u = _align_all(units, after_join)
    final_groups: list[list[dict[str, Any]]] = []
    for gi, grp in enumerate(after_join):
        uis = g_to_u[gi]
        g_kind = grp[0]["kind"]
        g_txt = _group_text(grp)
        if not uis:
            if g_kind == "footnote" or (
                g_kind == "heading"
                and len(_norm_words(g_txt)) <= 6
                and _is_non_prose_heading(g_txt, float_cells, float_blobs)
            ):
                for b in grp:
                    b["translate"] = False
                    b["segment"] = None
                    b["box"] = None
                    kept.append({"block": b["id"], "reason": "jats_demote"})
                layout_mutated = True
                continue
            final_groups.append(grp)
            continue

        matched_units = [units[ui] for ui in uis]
        has_kinds = {u.kind for u in matched_units}
        wlen = len(_norm_words(g_txt))
        new_kind = g_kind
        if "title" in has_kinds and wlen <= 40:
            new_kind = "title"
        elif g_kind in ("caption", "heading") and g_kind in has_kinds:
            new_kind = g_kind
        elif "caption" in has_kinds and "paragraph" not in has_kinds:
            new_kind = "caption"
        elif "heading" in has_kinds and "paragraph" not in has_kinds:
            new_kind = "heading"
        elif "paragraph" in has_kinds:
            new_kind = "paragraph"
        elif "footnote" in has_kinds:
            new_kind = "footnote"
        if new_kind != g_kind:
            for b in grp:
                b["kind"] = new_kind

        all_forms = [f for u in matched_units for f in u.formulas]
        if all_forms:
            _seed_leaked_formulas(grp, all_forms, block_chars, absorbed_math_chars)

        final_groups.append(grp)

    if layout_mutated:
        recompute_boxes(layout, kept)
        final_groups = [[b for b in grp if b.get("translate")] for grp in final_groups]
        final_groups = [grp for grp in final_groups if grp]

    return final_groups


def refine(
    layout: dict[str, Any],
    seg_groups: list[list[dict[str, Any]]],
    block_chars: dict[str, list[dict[str, Any]]],
    kept: list[dict[str, str]],
    absorbed_math_chars: set[tuple[int, int]],
    jats_path: Path,
    recompute_boxes: Callable[[dict[str, Any], list[dict[str, str]]], None],
) -> tuple[list[list[dict[str, Any]]], dict[str, Any]]:
    """Refine seg_groups using JATS XML if the mismatch guard passes; rolls back cleanly on any error.

    Returns (refined_seg_groups, report_dict) where report_dict has
    ``{"status": "applied" | "mismatch" | "error", "title": float, "body": float}``.
    """
    try:
        units, float_cells, float_blobs = _parse_jats(jats_path)
    except Exception:
        return seg_groups, {"status": "mismatch", "title": 0.0, "body": 0.0}
    if not units:
        return seg_groups, {"status": "mismatch", "title": 0.0, "body": 0.0}

    title_sim, body_ov = _check_match(units, layout, seg_groups)
    scores = {"title": round(title_sim, 4), "body": round(body_ov, 4)}
    if title_sim < TITLE_MIN or body_ov < BODY_MIN:
        return seg_groups, {"status": "mismatch", **scores}

    try:
        w_layout, w_groups, w_bchars, w_kept, w_abs = copy.deepcopy(
            (layout, seg_groups, block_chars, kept, absorbed_math_chars)
        )
        final_groups = _run_passes(
            units, float_cells, float_blobs, w_layout, w_groups, w_bchars, w_kept, w_abs, recompute_boxes
        )
    except Exception:
        return seg_groups, {"status": "error", **scores}

    layout.clear()
    layout.update(w_layout)
    block_chars.clear()
    block_chars.update(w_bchars)
    kept[:] = w_kept
    absorbed_math_chars.clear()
    absorbed_math_chars.update(w_abs)
    return final_groups, {"status": "applied", **scores}
