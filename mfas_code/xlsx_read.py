"""Minimal .xlsx reader. Pure stdlib.

An .xlsx file is a zip of XML parts. Everything needed here is in three of
them: `xl/workbook.xml` names the sheets, `xl/_rels/workbook.xml.rels` maps
each sheet to its own XML part, and `xl/sharedStrings.xml` holds the string
table that cells of type "s" index into.

Only what this project needs is implemented: reading a named sheet as rows
of strings. No styles, no formulas (the cached value is returned), no dates.
Cells are placed by their own `r` reference rather than by position, because
a row omits empty cells entirely -- reading them in order without checking
`r` silently shifts every value left of a gap, which is the obvious way to
corrupt an adjacency matrix.

usage:
    from xlsx_read import sheet_names, sheet_rows
    for row in sheet_rows("book.xlsx", "male chem synapse adjacency"):
        ...
"""
import zipfile
import xml.etree.ElementTree as ET

NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
RNS = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"


def _colnum(ref):
    """'BC12' -> 54 (zero-based column index)."""
    n = 0
    for ch in ref:
        if ch.isalpha():
            n = n * 26 + (ord(ch.upper()) - 64)
        else:
            break
    return n - 1


def _targets(z):
    wb = ET.fromstring(z.read("xl/workbook.xml"))
    rels = ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))
    tgt = {r.get("Id"): r.get("Target") for r in rels}
    out = {}
    for sh in wb.iter(f"{NS}sheet"):
        t = tgt[sh.get(f"{RNS}id")].lstrip("/")
        out[sh.get("name")] = t if t.startswith("xl/") else "xl/" + t
    return out


def sheet_names(path):
    with zipfile.ZipFile(path) as z:
        return list(_targets(z))


def sheet_rows(path, want):
    """Yield each row of sheet `want` as a list of strings."""
    with zipfile.ZipFile(path) as z:
        shared = []
        if "xl/sharedStrings.xml" in z.namelist():
            sst = ET.fromstring(z.read("xl/sharedStrings.xml"))
            for si in sst.iter(f"{NS}si"):
                shared.append("".join(t.text or "" for t in si.iter(f"{NS}t")))
        targets = _targets(z)
        if want not in targets:
            raise KeyError(f"no sheet {want!r}; have {list(targets)}")
        root = ET.fromstring(z.read(targets[want]))
        for row in root.iter(f"{NS}row"):
            cells = {}
            for c in row.iter(f"{NS}c"):
                t = c.get("t")
                if t == "inlineStr":
                    node = c.find(f"{NS}is")
                    txt = ("".join(x.text or "" for x in node.iter(f"{NS}t"))
                           if node is not None else "")
                else:
                    v = c.find(f"{NS}v")
                    if v is None:
                        txt = ""
                    elif t == "s":
                        txt = shared[int(v.text)]
                    else:
                        txt = v.text or ""
                cells[_colnum(c.get("r", "A1"))] = txt
            yield [cells.get(i, "") for i in range(max(cells) + 1)] if cells else []
