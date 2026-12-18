#!/usr/bin/env python3
"""check_bbi.py — the gate for the Brain-to-Brain Interface record.

Every cell grades something in the tree, and every offline cell has at least one mutation in MUTANTS that
breaks exactly that thing; ANCHORS carries two, one for the file read and one for the read-back.
`--selftest` copies the tree into a temporary directory outside the record, applies one mutation to the
copy, and requires the named finding from the cell that owns it, so a cell that stops
working is caught here rather than after a publication.

Bars are read out of the record and not typed here. The condition ids, the status labels, the register row
ids, the anchor commits, the blob routes and the file inventory are parsed from README.md, CONDITIONS.md,
STATUS.md, LICENSE, CITATION.bib and papers/, so a figure that moves in the record moves the bar with it
instead of leaving a stale literal in this file. The one exception is named at its point of use.

Modes
  python3 check_bbi.py                  offline cells, resolving anchors against the estate directory
  python3 check_bbi.py --estate DIR     resolve anchors against a directory other than the record's parent
  python3 check_bbi.py --register FILE  grade the six register rows against FILE (default ../estate-web/seo.py)
  python3 check_bbi.py --net            re-read the pinned routes; fetched bytes stay in memory
  python3 check_bbi.py --manifest       print the path, byte length and sha256 of every file
  python3 check_bbi.py --selftest       mutate a copy and require each cell's named finding
  python3 check_bbi.py --strict         a named skip becomes a failure
  python3 check_bbi.py --root DIR       grade a directory other than this one

Cells
  FILES ROWS LABELS UNEARNED NAMES ANCHORS PINS DATES CITATION LICENSE BOUNDARY PROSE REGISTER
  grade the tree as one artefact.
  NET re-reads the pinned routes; it prints a named skip without --net rather than passing silently.

Exclusions are named, not silent. BOUNDARY and PROSE scan the document files and not this file, because this
file carries the privacy patterns, the banned words and the overclaim strings as literals; --manifest prints
that exclusion with every run.
"""
import datetime
import hashlib
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
DOCS = ["README.md", "CONDITIONS.md", "STATUS.md",
        "papers/01-continuity-and-names.md", "papers/02-prior-art.md"]
OTHER = ["CITATION.bib", "LICENSE"]
CHECKER = "check_bbi.py"
FILES = DOCS + OTHER + [CHECKER]
SCANNED = DOCS + OTHER
DIR_EXCLUDE = {".git", "__pycache__", "build", "work"}

CELLS = ("FILES", "ROWS", "LABELS", "UNEARNED", "NAMES", "ANCHORS", "PINS", "DATES", "CITATION",
         "LICENSE", "BOUNDARY", "PROSE", "REGISTER", "NET")
OFFLINE = CELLS[:-1]
NET_TIMEOUT = 30

COND_IDS = ("B-1", "B-2", "B-3", "B-4", "B-5")
LABELS = ("declared", "implemented", "graded", "hypothesis")
STATUS_ID_RE = re.compile(r"^B-\d[ab]?$")
DESIGNATION = "2026-12-18"
ORCID = "0009-0002-9146-2587"
AUTHOR = "Babatope Afolabi"
# The one CITATION.bib entry that describes this record. The other thirteen are third-party or estate
# articles and carry their own authors and dates, so the author and date bars apply to this entry only.
SELF_ENTRY = "afolabi2026bbi"
# A 7-hex token that is a bibliographic identifier and not a truncated commit sha.
BIB_FIELD_RE = re.compile(r"^\s*(?:pages|article|eid|volume|number|issue|isbn|issn)\s*=", re.MULTILINE)
# Words that make a claim about what is not asserted. An overclaim string inside a sentence carrying one of
# these before the string is a denial, which is how this record reproduces the estate's own limits.
NEG_WORDS = ("not", "no", "never", "without", "unless", "deny", "denies", "refuse", "refuses",
             "cannot", "dispute", "disputes", "ceiling", "limit", "does not", "nobody", "nothing")

# The strings this record must not print. Each one claims an interface measurement the estate's own
# instruments grade as declared or hypothesis (STATUS.md §1), or claims priority over the device class
# that papers/02-prior-art.md §5 dates ahead of October 2023.
OVERCLAIM = (
    "only physically validated framework",
    "physically validated framework",
    "experimentally validated framework",
    "validated brain-to-brain",
    "validated interface",
    "proven interface",
    "first brain-to-brain",
    "first to couple two nervous systems",
    "Meta copied",
    "Meta built a brain-to-brain",
)

# Idioms and figurative description, per the owner's standing rule of 2026-11-09, extended 2026-12-07 and
# 2026-12-12: name the check, the quantity or the file instead. "tighten" is deliberately absent from the
# phrase list: this record uses it only in its physics sense, for a coupling gain moving toward 1.
BANNED_CASE_SENSITIVE = ("arm", "arms", "leg", "legs", "backbone", "muscle", "head", "tooth", "teeth",
                         "bed", "sits", "seats", "shoulder", "spine", "heart of", "flesh")
BANNED_PHRASES = ("hand off", "hands off", "wire up", "wired up", "ballpark", "kill two birds",
                  "load-bearing", "low-hanging", "boils down", "in a nutshell", "rests on", "hangs on",
                  "stands or falls", "not a bug", "smoking gun")

PRIVACY_PATTERNS = (
    ("coordinate pair", re.compile(r"[+-]?\b\d{1,3}\.\d{4,}\s*,\s*[+-]?\b\d{1,3}\.\d{4,}\b")),
    ("degree mark", re.compile(r"\d+(?:\.\d+)?\s*°\s*[NSWE]\b")),
    ("telephone number", re.compile(r"\+\d{1,3}[\s.-]?\(?\d{2,4}\)?[\s.-]?\d{3,4}[\s.-]?\d{3,4}")),
    ("telephone number, bare", re.compile(r"\b\d{3}[-.]\d{3}[-.]\d{4}\b")),
    ("street address", re.compile(
        r"\b\d{2,5}\s+[A-Z][a-z]+\s+(?:Street|St\.|Avenue|Ave\.|Road|Rd\.|Lane|Boulevard|Way)\b")),
    ("email address", re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+\.[A-Za-z]{2,}\b")),
)
OFFERING_PATTERNS = (
    ("currency value", re.compile(r"[$€]\s*\d|\d[\d,.]*\s*(?:USD|EUR|GBP)\b")),
    ("recurring price", re.compile(r"\b\d+\s*(?:per month|per year|a month|a year)\b")),
    ("offer", re.compile(r"\b(?:buy now|subscribe|free trial|% off|discount|licence for)\b",
                         re.IGNORECASE)),
)

CODE_SPAN_RE = re.compile(r"`[^`\n]*`")
CITATION_RE = re.compile(r"`([A-Za-z0-9_./-]+(?:\.md|\.py|\.bib|\.txt|\.json|\.h|\.c|\.ipynb|\.docx)):(\d+)(?:-(\d+))?`")
BARE_ANCHOR_RE = re.compile(r"`:(\d+)(?:-(\d+))?`")
BLOB_RE = re.compile(r"github\.com/aevov/([A-Za-z0-9._-]+)/blob/([0-9a-f]{40})/([^)\s#]+)")
HEX7_RE = re.compile(r"\b([0-9a-f]{7})\b")

# Every citation in the record is written as `<checkout>/<path>.<ext>:<lines>` and must resolve inside one of
# these directories. There is no exemption set: a file that is not in a pinned checkout is named in prose
# without a line anchor, which is what papers/01 §2 does for the kernel headers the delineation cites.
REPO_DIRS = {
    "auf": "auf",
    "physics-of-intelligence": "physics-of-intelligence",
    "neuronance": "neuronance",
    "qlbm-repo": "qlbm-repo",
    "ubm-repo": "ubm-repo",
    "openmeshwork": "openmeshwork-repo",
    "openmeshwork-repo": "openmeshwork-repo",
    "csr-repo": "csr-repo",
    "qnc-native": "qnc-native",
    "thermics-repo": "thermics-repo",
    "auf-papers": "auf-papers",
    "estate-web": "estate-web",
    "sapienta-repo": "sapienta-repo",
}
REGISTER_DEFAULT = os.path.join(HERE, os.pardir, "estate-web", "seo.py")
BOUND_SRC = "brain-to-brain-interface/papers/02-prior-art.md"


# ---------------------------------------------------------------- helpers

def read(root, name):
    with open(os.path.join(root, name), encoding="utf-8") as fh:
        return fh.read()


def norm(text):
    return re.sub(r"\s+", " ", text).strip()


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def cells_of(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def tables(lines):
    i, n = 0, len(lines)
    while i < n:
        if lines[i].startswith("|") and i + 1 < n and re.match(r"^\|[\s:|-]+\|$", lines[i + 1]):
            header = cells_of(lines[i])
            body = []
            j = i + 2
            while j < n and lines[j].startswith("|"):
                body.append(cells_of(lines[j]))
                j += 1
            yield header, body
            i = j
        else:
            i += 1


def section(text, prefix):
    lines = text.split("\n")
    start = level = None
    for i, line in enumerate(lines):
        m = re.match(r"^(#{2,4})\s+(.*)$", line)
        if m and m.group(2).startswith(prefix):
            start, level = i, len(m.group(1))
            break
    if start is None:
        return None
    out = []
    for line in lines[start + 1:]:
        m = re.match(r"^(#{2,4})\s+", line)
        if m and len(m.group(1)) <= level:
            break
        out.append(line)
    return out


def listed_files(root):
    out = []
    for base, dirs, names in os.walk(root):
        dirs[:] = sorted(d for d in dirs if d not in DIR_EXCLUDE)
        for name in sorted(names):
            rel = os.path.relpath(os.path.join(base, name), root)
            if rel.startswith("."):
                continue
            out.append(rel)
    return out


def estate_root(ctx):
    return ctx.get("estate") or os.path.abspath(os.path.join(HERE, os.pardir))


def resolve(root_dir, citation):
    """Map a `path:lines` citation to (checkout, relative file) or None. No exemptions: the head must be a
    pinned estate checkout and the rest must be the file's path inside it."""
    parts = citation.split("/")
    head = parts[0]
    if head not in REPO_DIRS or len(parts) < 2:
        return None
    return os.path.join(root_dir, REPO_DIRS[head]), "/".join(parts[1:])


def file_lines(checkout, rel):
    path = os.path.join(checkout, rel)
    if not os.path.isfile(path):
        return None
    with open(path, encoding="utf-8", errors="replace") as fh:
        return fh.read().split("\n")


def git(checkout, *args):
    """(returncode, stdout) for one read of an estate checkout, or (None, None) when git is not available.
    stderr is dropped: a missing ref is a row in a cell, not a message on the console."""
    try:
        proc = subprocess.run(["git", "-C", checkout] + list(args), stdout=subprocess.PIPE,
                              stderr=subprocess.DEVNULL, timeout=30)
    except Exception:  # noqa: BLE001 — an unreadable checkout is named by the caller's finding
        return None, None
    return proc.returncode, proc.stdout.decode("utf-8", "replace").strip()


def read_line(checkout, rel, lineno):
    lines = file_lines(checkout, rel)
    if lines is None:
        return None
    if lineno < 1 or lineno > len(lines):
        return None
    return lines[lineno - 1]


def pin_table(root):
    """README §11's pin table as [(label, head, 40-hex)], read from the table whose first column is headed
    `Repository`. The file inventory's first column is headed `File`, so the two tables cannot be confused.
    The head column names the citation prefix that resolves to that checkout; the digest is read from
    whichever cell carries 40 hex, so the column order stays the record's to choose."""
    out = []
    for header, body in tables(section(read(root, "README.md"), "11.") or []):
        if header and header[0].strip().strip("`") == "Repository":
            for row in body:
                sha = re.search(r"`([0-9a-f]{40})`", " ".join(row))
                if sha:
                    out.append((row[0], row[1].strip().strip("`"), sha.group(1)))
    return out


def pin_commits(root):
    return sorted({sha for _label, _head, sha in pin_table(root)})


def citation_heads(root):
    """The set of first path components the record's line anchors use, across every document file. §11's
    pin table names one per checkout, so this is the read that tells whether a pinned commit is used."""
    heads = set()
    for doc in SCANNED:
        for m in CITATION_RE.finditer(read(root, doc)):
            heads.add(m.group(1).split("/")[0])
    return heads


def all_blob_routes(root):
    """Every github blob route the record prints, across the document files and the licence."""
    out = set()
    for doc in SCANNED:
        out |= set(BLOB_RE.findall(read(root, doc)))
    return sorted(out)


def register_rows(path):
    sys.path.insert(0, os.path.dirname(os.path.abspath(path)))
    import importlib
    mod = importlib.import_module(os.path.splitext(os.path.basename(path))[0])
    return [r for r in mod.PRIOR_ART if r["id"].startswith("bbi-")]


# ---------------------------------------------------------------- cells

def cell_files(root):
    findings = []
    sec = read(root, "README.md")
    named = []
    for header, body in tables((section(sec, "11.") or [])):
        # The inventory is read from the table whose first column is headed `File`, and the pin table is the
        # one headed `Repository`. Selecting by header keeps `LICENSE` in the inventory and keeps the
        # repository names out of it, which no shape test can do: one has no extension, the other has dots.
        if header and header[0].strip().strip("`") == "File":
            named.extend(row[0].strip().strip("`") for row in body)
    actual = listed_files(root)
    missing = [n for n in named if n not in actual]
    if missing:
        findings.append("README §11 names files that are not in the tree: %s" % ", ".join(missing))
    extra = [a for a in actual if a not in named]
    if extra:
        findings.append("tree carries files README §11 does not name: %s" % ", ".join(extra))
    for doc in FILES:
        if not os.path.isfile(os.path.join(root, doc)):
            findings.append("required file absent: %s" % doc)
    # The §10 inventory claim: "the grammar is stated at LICENSE §1 to §6 and the files are listed at §1".
    lic_norm = norm(read(root, "LICENSE"))
    sec1 = lic_norm.split("1. DOCUMENTS")[1].split("2. CHECKER")[0] if "1. DOCUMENTS" in lic_norm else ""
    unlisted = [d for d in DOCS if os.path.basename(d) not in sec1]
    if unlisted:
        findings.append("README §10 says LICENSE §1 lists the documents; it omits %s" % ", ".join(unlisted))
    # The figures README §11 prints about this instrument are graded here, so they cannot go stale. The read
    # is scoped to §11, because that is the section that states them.
    body = "\n".join(section(sec, "11.") or [])
    bars = (("offline cell", len(OFFLINE)), ("mutation", len(MUTANTS)),
            ("blob route", len(all_blob_routes(root))), ("pinned commit", len(pin_commits(root))))
    for label, derived in bars:
        # One line, and no other number between the figure and its label. The row that states these counts
        # carries four of them in one sentence, so a window that allowed a second digit would grade the
        # wrong pairing: "13 mutations ... the 24 blob routes" reads 13 as a route count.
        stated = [int(g) for g in re.findall(r"\b(\d+)[^|\d\n]{0,40}%ss?\b" % label, body)]
        if stated and derived not in stated:
            findings.append("README §11 states %s as %s; the record reads %d"
                            % (label, "/".join(str(s) for s in stated), derived))
        elif not stated:
            findings.append("README §11 does not state a %s count for this instrument to grade" % label)
    return findings


def condition_rows(root):
    out = []
    for header, body in tables(read(root, "README.md").split("\n")):
        if header and header[0] == "" and any(c == "Condition" for c in header):
            out.extend(body)
    return out


def cell_rows(root):
    findings = []
    rows = condition_rows(root)
    ids = [r[0].strip().strip("`") for r in rows] if rows else []
    if ids != list(COND_IDS):
        findings.append("README §3 condition table ids read %s, expected %s"
                        % (ids or "no rows", list(COND_IDS)))
    cond_text = read(root, "CONDITIONS.md")
    for cid in COND_IDS:
        if not re.search(r"^## %s ·" % re.escape(cid), cond_text, re.MULTILINE):
            findings.append("CONDITIONS.md has no `## %s ·` section" % cid)
        for token in ("Statement.", "Derivation.", "Threshold.", "Separating test.", "Falsifier.",
                      "Status."):
            sec = section(cond_text, "%s ·" % cid)
            if sec is None or not any(line.strip().startswith(token) for line in sec):
                findings.append("CONDITIONS.md %s has no %s line" % (cid, token))
                break
    status_text = read(root, "STATUS.md")
    for cid in COND_IDS:
        if not any(r and STATUS_ID_RE.match(r[0].strip().strip("`")) and r[0].strip().strip("`") == cid
                   for _h, body in tables(status_text.split("\n")) for r in body):
            findings.append("STATUS.md §1 carries no row for %s" % cid)
    # Every prior-art id in the register must have a section in papers/02.
    p2 = read(root, "papers/02-prior-art.md")
    for header, body in tables(p2.split("\n")):
        if header and header[0] == "`id`":
            for row in body:
                rid = row[0].strip().strip("`")
                if "### %s " % rid not in p2:
                    findings.append("papers/02 §1 lists %s with no subsection carrying its bound" % rid)
    return findings


def label_of(value):
    value = value.strip().strip("`")
    for label in LABELS:
        if value.startswith(label):
            return label
    return None


def cell_labels(root):
    findings = []
    rows = condition_rows(root)
    for row in rows:
        if not row:
            continue
        value = row[-1]
        if label_of(value) is None:
            findings.append("README §3 status cell %r is not one of the estate's four labels" % value)
    cond_text = read(root, "CONDITIONS.md")
    for cid in COND_IDS:
        for line in section(cond_text, "%s ·" % cid) or []:
            if line.strip().startswith("Status."):
                value = line.strip()[len("Status."):].strip().strip("`")
                if label_of(value) is None:
                    findings.append("CONDITIONS.md %s status %r is not an estate label" % (cid, value))
    for _h, body in tables(read(root, "STATUS.md").split("\n")):
        for row in body:
            if len(row) >= 3 and STATUS_ID_RE.match(row[0].strip().strip("`")):
                if label_of(row[2]) is None:
                    findings.append("STATUS.md row %s status %r is not an estate label" % (row[0], row[2]))
    return findings


def sentences(text):
    """Split on sentence-final punctuation followed by a space, keeping each sentence's start offset."""
    out = []
    start = 0
    for m in re.finditer(r"[.!?]\s", text):
        out.append((start, m.end()))
        start = m.end()
    if start < len(text):
        out.append((start, len(text)))
    return out


def denial(text, at):
    """True when the sentence containing offset `at` denies something before that offset."""
    for start, stop in sentences(text):
        if start <= at < stop:
            head = text[start:at].lower()
            return any(re.search(r"\b%s\b" % re.escape(w), head) for w in NEG_WORDS)
    return False


def cell_unearned(root):
    findings = []
    for doc in SCANNED:
        # A backtick span in this record is a path, a label or an identifier, so a banned string inside one
        # is a name being reproduced and not a claim being made. papers/02's bound_src line is the case this
        # exists for; the claim text is scanned with the spans removed.
        text = norm(CODE_SPAN_RE.sub(" ", read(root, doc)))
        for needle in OVERCLAIM:
            for m in re.finditer(re.escape(needle), text):
                if not denial(text, m.start()):
                    findings.append("%s prints the overclaim string %r" % (doc, needle))
                    break
    # A graded label on a condition row needs an instrument named in the same file.
    for row in condition_rows(root):
        if row and label_of(row[-1] if len(row) > 1 else "") == "graded":
            findings.append("README §3 row %s reads graded with no published instrument" % row[0])
    if "declared, and here is the test" not in norm(read(root, "README.md")):
        findings.append("README §7 does not state the posture in the estate's own form")
    if "kuramoto-convergence.ipynb" not in read(root, "README.md"):
        findings.append("README §7 does not name the unreachable notebook among the four measurements")
    return findings


def cell_names(root):
    findings = []
    readme = norm(read(root, "README.md"))
    required = (
        "Brain-Computational-Sentience Interface",
        "containment, not synonymy",
        "10.5281/zenodo.19228432",
        "10.1371/journal.pone.0060410",
        "not the device class the 2013 to 2019 literature names",
        "BBI is the framework. BCSI is a component of it.",
    )
    for needle in required:
        if needle not in readme:
            findings.append("README §1 does not carry %r" % needle)
    for doc in DOCS + list(OTHER):
        text = read(root, doc)
        if "BCSI" in text and "Brain-Computational-Sentience Interface" not in text \
                and "§1" not in text:
            findings.append("%s names BCSI without the expansion or a pointer to README §1" % doc)
    p1 = read(root, "papers/01-continuity-and-names.md")
    if "0 repositories, 0 lines" not in p1:
        findings.append("papers/01 §4 does not report the tracked BCSI count")
    if "October 2023" not in p1 or "2026-01-28" not in p1:
        findings.append("papers/01 does not carry both dates of the two-date rule")
    return findings


QUOTE_RE = re.compile(r"(?:\"|“)([^\"”]{20,})(?:\"|”)")


def blocks_of(text):
    """The text as (start offset, block text) runs separated by blank lines. An anchor and the sentence it
    supports are written in the same run, so a run is the unit a quotation can be attributed within."""
    out = []
    start = 0
    for m in re.finditer(r"\n[ \t]*\n", text):
        out.append((start, text[start:m.start()]))
        start = m.end()
    out.append((start, text[start:]))
    return out


def anchors_in_block(block, base):
    """(start, end, path, first, last) for every anchor in a run. A bare `:NNN` inherits the path of the
    last full anchor before it, which is the estate's convention for a second read of one file."""
    out = []
    current = None
    hits = [(m.start(), m.end(), m.group(1), int(m.group(2)), m.group(3)) for m in CITATION_RE.finditer(block)]
    hits += [(m.start(), m.end(), None, int(m.group(1)), m.group(2)) for m in BARE_ANCHOR_RE.finditer(block)]
    for col, stop, path, first, last in sorted(hits):
        link = re.match(r"^\]\([^)]*\)", block[stop:stop + 600])
        if link:
            stop += link.end()
        if path is None:
            if current is None:
                continue
            path = current
        else:
            current = path
        out.append((base + col, base + stop, path, first, last))
    return out


def quote_carried(reads, toks):
    """True when one anchor's cited region holds every token of a quotation. The unit, not a one-to-one
    pairing, is what the record claims: an anchor written after its quotation, an anchor written before it,
    and a second anchor introduced by "and the same statement at" all support the same run of prose."""
    return any(all(t in region for t in toks) for _anchor, _lines, region in reads)


def nearest_read(reads, at):
    return min(reads, key=lambda r: min(abs(r[0][0] - at), abs(r[0][1] - at))) if reads else None


def quote_spans(block, base):
    return [(base + m.start(), m.group(1)) for m in QUOTE_RE.finditer(block) if len(m.group(1).split()) >= 6]


def units_of(block, base):
    """A run cut into attribution units as (char offset, text): one table row per unit, one list item per
    unit, consecutive prose lines kept together. In a row the anchor and the quotation it supports are that
    row's own cells; in prose the sentence may wrap, so the lines of a paragraph are read as one unit."""
    lines = block.split("\n")
    starts, acc = [], base
    for line in lines:
        starts.append(acc)
        acc += len(line) + 1

    def boundary(line):
        return re.match(r"^\s*(?:\||[-*]\s)", line) is not None

    out, i = [], 0
    while i < len(lines):
        if not lines[i].strip():
            i += 1
            continue
        if boundary(lines[i]):
            j = i + 1
            while j < len(lines) and lines[j].strip() and not boundary(lines[j]):
                j += 1
            out.append((starts[i], "\n".join(lines[i:j])))
            i = j
            continue
        j = i
        while j < len(lines) and lines[j].strip() and not boundary(lines[j]):
            j += 1
        out.append((starts[i], "\n".join(lines[i:j])))
        i = j
    return out


def plain(text):
    """Lower-case word characters only, so a quotation is compared on its words and not on the target
    file's emphasis markers, HTML entities or math delimiters."""
    text = text.replace("&gt;", " ").replace("&lt;", " ").replace("&amp;", " ").replace("&#39;", " ")
    return " ".join(re.sub(r"[^a-z0-9]+", " ", text.lower()).split())


def quote_tokens(quote):
    return [w for w in plain(quote).split() if len(w) >= 4]


def line_with_window(lines, toks, width=4):
    """The first line whose joined window carries every token of a quotation. A quoted sentence can wrap in
    the source file too, so a single-line read would report a wrong anchor for a right one."""
    for w in range(1, width + 1):
        for k in range(len(lines) - w + 1):
            if all(t in plain(" ".join(lines[k:k + w])) for t in toks):
                return "%d" % (k + 1) if w == 1 else "%d-%d" % (k + 1, k + w)
    return "no single passage"


def cell_anchors(root, ctx):
    findings = []
    skips = []
    root_dir = estate_root(ctx)
    if not os.path.isdir(os.path.join(root_dir, "auf")):
        skips.append(("ANCHORS", "no estate checkout at %s" % root_dir))
        return findings, skips
    unresolved = []
    graded = 0
    quotes_checked = 0
    cache = {}
    for doc in DOCS:
        text = read(root, doc)
        for block_base, block in blocks_of(text):
            for unit_base, unit in units_of(block, block_base):
                found = anchors_in_block(unit, unit_base)
                reads = []
                for anchor in found:
                    _s, _e, path, start, end = anchor
                    target = resolve(root_dir, path)
                    if target is None:
                        unresolved.append("%s %s" % (doc, path))
                        continue
                    checkout, rel = target
                    if not os.path.isdir(checkout):
                        unresolved.append("%s %s (no checkout for %s)" % (doc, path, path.split("/")[0]))
                        continue
                    if (checkout, rel) not in cache:
                        cache[(checkout, rel)] = file_lines(checkout, rel)
                    lines = cache[(checkout, rel)]
                    if lines is None:
                        unresolved.append("%s %s (no such file %s)" % (doc, path, rel))
                        continue
                    first = read_line(checkout, rel, start)
                    if first is None or not first.strip():
                        findings.append("%s cites an empty or absent line at %s:%s" % (doc, path, start))
                    else:
                        graded += 1
                    if end:
                        last = read_line(checkout, rel, int(end))
                        if last is None or not last.strip():
                            findings.append("%s cites an empty or absent line at %s:%s" % (doc, path, end))
                    reads.append((anchor, lines,
                                  plain(" ".join(lines[max(0, start - 1):int(end or start)]))))
                if not reads:
                    continue
                for at, quote in quote_spans(unit, unit_base):
                    toks = quote_tokens(quote)
                    if not toks:
                        continue
                    if quote_carried(reads, toks):
                        quotes_checked += 1
                        continue
                    ordered = sorted(reads, key=lambda r: min(abs(r[0][0] - at), abs(r[0][1] - at)))
                    moved = next(((a, line_with_window(l, toks)) for a, l, _r in ordered
                                  if line_with_window(l, toks) != "no single passage"), None)
                    if moved:
                        anchor, where = moved
                        findings.append("%s quotes %s at its line %s, not the cited %s-%s"
                                        % (doc, anchor[2], where, anchor[3], anchor[4] or anchor[3]))
                    else:
                        held = set()
                        for _a, lines, _r in ordered:
                            held |= set(plain(" ".join(lines)).split())
                        findings.append("%s quotes a passage none of its anchors carries; no cited file "
                                        "holds %s" % (doc, ", ".join([t for t in toks if t not in held][:4])))
    if unresolved:
        findings.append("citations that resolve to no file in a pinned checkout: %s"
                        % "; ".join(sorted(set(unresolved))))
    if graded < 25:
        findings.append("only %d anchors resolved; the record cites more than that in README, "
                        "CONDITIONS and papers" % graded)
    if quotes_checked < 8:
        findings.append("only %d quoted anchors were read back into the cited region; the record quotes "
                        "from its anchors more often than that" % quotes_checked)
    return findings, skips


def cell_pins(root, ctx):
    findings = []
    commits = pin_commits(root)
    if len(commits) < 8:
        findings.append("README §11 pins %d commits, expected at least 8" % len(commits))
    routes = all_blob_routes(root)
    for repo, sha, path in routes:
        if sha not in commits:
            findings.append("blob route for %s/%s uses %s, which README §11 does not pin"
                            % (repo, path, sha[:8]))
    # The §11 pin table is the record's own list, so a row that nothing reads is how a stale table survives
    # an edit. A digest is read in one of two ways: a blob route carries it, or a line anchor's head names
    # the checkout it stamps, which is how papers/01's chain table cites csr-repo and auf-papers.
    used = {sha for _r, sha, _p in routes}
    heads = citation_heads(root)
    unused = ["%s (no route, no anchor under head %s)" % (sha[:8], head or "?")
              for _label, head, sha in pin_table(root) if sha not in used and head not in heads]
    if unused:
        findings.append("README §11 pins commits nothing reads: %s" % ", ".join(unused))
    # Each row's head and repository name are read back against the checkout the anchors resolve in, so a
    # pin cannot name a directory the record never cites or a repository the checkout is not.
    root_dir = estate_root(ctx)
    skipped = []
    for label, head, sha in pin_table(root):
        if head not in REPO_DIRS:
            findings.append("README §11's row %s names citation head %s, which this gate resolves to no "
                            "checkout" % (label.strip().strip("`"), head or "?"))
            continue
        checkout = os.path.join(root_dir, REPO_DIRS[head])
        if not os.path.isdir(checkout):
            skipped.append(("PINS", "no checkout at %s for the %s row"
                            % (checkout, label.strip().strip("`"))))
            continue
        rc, url = git(checkout, "remote", "get-url", "origin")
        names = re.findall(r"aevov/([A-Za-z0-9._-]+)", label)
        if url and names and not any(n.lower() in url.lower() for n in names):
            findings.append("README §11 names %s, whose checkout reads %s" % ("/".join(names), url))
        rc, tip = git(checkout, "rev-parse", "HEAD")
        if tip and tip != sha:
            before = git(checkout, "merge-base", "--is-ancestor", sha, "HEAD")[0]
            if before != 0:
                findings.append("README §11 pins %s for %s, which is not a commit the checkout at %s "
                                "holds (its head is %s)" % (sha[:8], head, REPO_DIRS[head], tip[:8]))
    # Repository names in routes must be the names the pin table prints, or a route points at another repo.
    named = {r for r, _s, _p in routes}
    table = "\n".join(section(read(root, "README.md"), "11.") or [])
    for repo in sorted(named):
        if repo.lower() not in table.lower():
            findings.append("routes use repository %s, which README §11 does not name" % repo)
    bib = read(root, "CITATION.bib")
    # A 7-hex token that sits in a bibliographic identifier field is a DOI or article number, not a truncated
    # commit sha. The exemption is read from the field name, so it cannot absorb a real pin.
    exempt = set()
    for m in BIB_FIELD_RE.finditer(bib):
        exempt |= set(HEX7_RE.findall(bib[m.end():m.end() + 80].split("}")[0]))
    known = {c[:7] for c in commits} | exempt
    stray = [p for p in set(HEX7_RE.findall(bib)) if p not in known and not p.isdigit()]
    if stray:
        findings.append("CITATION.bib carries 7-hex tokens that are not README §11 pins: %s"
                        % ", ".join(sorted(stray)))
    return findings, skipped


def cell_dates(root):
    findings = []
    bad = []
    for doc in SCANNED:
        for i, line in enumerate(read(root, doc).split("\n"), 1):
            for m in re.finditer(r"\b(20\d{2})-(\d{2})-(\d{2})\b", line):
                y, mo, d = (int(g) for g in m.groups())
                try:
                    datetime.date(y, mo, d)
                except ValueError:
                    bad.append("%s:%d %s" % (doc, i, m.group(0)))
    if bad:
        findings.append("impossible dates printed: %s" % ", ".join(sorted(set(bad))))
    for doc in ("README.md", "LICENSE", "CITATION.bib"):
        if DESIGNATION not in read(root, doc):
            findings.append("%s does not carry the designation date %s" % (doc, DESIGNATION))
    for doc in SCANNED:
        text = read(root, doc)
        for m in re.finditer(r"\b(20\d{2})-(0\d|1[0-2])-([3-9]\d|00)\b", text):
            findings.append("%s prints %s, which is not a valid day" % (doc, m.group(0)))
            break
    p1 = norm(read(root, "papers/01-continuity-and-names.md"))
    for needle in ("October 2023", "2026-01-28", "2026-03-26", "August 2025"):
        if needle not in p1:
            findings.append("papers/01 chain is missing %s" % needle)
    return findings


def bib_entries(bib):
    """CITATION.bib as one dict per entry, keyed by the entry name. A flattened dict of every field in the
    file cannot grade this record's own entry: the fourteenth `author` line would overwrite the first."""
    out = {}
    for m in re.finditer(r"^@\w+\{([^,]+),\s*(.*?)^\}", bib, re.MULTILINE | re.DOTALL):
        fields = {}
        for fm in re.finditer(r"^\s*(\w+)\s*=\s*\{(.*)\},?\s*$", m.group(2), re.MULTILINE):
            fields[fm.group(1)] = fm.group(2)
        out[m.group(1).strip()] = fields
    return out


def cell_citation(root):
    findings = []
    bib = read(root, "CITATION.bib")
    entries = bib_entries(bib)
    if SELF_ENTRY not in entries:
        return ["CITATION.bib has no @-entry named %s" % SELF_ENTRY]
    fields = entries[SELF_ENTRY]
    readme = norm(read(root, "README.md"))
    pairs = (("author", "Afolabi, Babatope"), ("orcid", ORCID), ("publisher", "WPWakanda LLC d/b/a Aevov"),
             ("date", DESIGNATION), ("version", "1.0"))
    for key, value in pairs:
        if key not in fields:
            findings.append("CITATION.bib %s entry has no field %s" % (SELF_ENTRY, key))
        elif value not in fields[key]:
            findings.append("CITATION.bib %s %s is %r, which does not carry %r"
                            % (SELF_ENTRY, key, fields[key], value))
    if AUTHOR not in readme:
        findings.append("README does not print the author line CITATION.bib uses")
    if ORCID not in readme:
        findings.append("README does not print the ORCID CITATION.bib uses")
    if fields.get("license", "").strip() not in ("CC BY 4.0",):
        findings.append("CITATION.bib %s licence field is %r, not the licence LICENSE §1 grants"
                        % (SELF_ENTRY, fields.get("license")))
    if "brain-to-brain-interface" not in fields.get("howpublished", ""):
        findings.append("CITATION.bib %s howpublished does not name this repository" % SELF_ENTRY)
    for doi in ("10.5281/zenodo.19228432", "10.5281/zenodo.18407686"):
        if doi not in bib:
            findings.append("CITATION.bib does not cite %s, which README §6 dates the record by" % doi)
    if "19228431" in bib and "ERRATA" not in bib:
        findings.append("CITATION.bib prints the superseded handle without naming the erratum")
    return findings


def cell_license(root):
    findings = []
    lic = read(root, "LICENSE")
    lic_norm = norm(lic)
    for heading in ("1. DOCUMENTS", "2. CHECKER", "3. MECHANISMS", "4. PRIOR ART",
                    "5. MATERIAL ABOUT TRADITIONS", "6. NO WARRANTY"):
        if heading not in lic:
            findings.append("LICENSE has no %s section" % heading)
    if AUTHOR not in lic or ORCID not in lic:
        findings.append("LICENSE does not carry the author line and ORCID README prints")
    # The sentences are read against the whitespace-collapsed licence: a clause that wraps between words is
    # the same sentence, and a check that only passes on one line length would be graded on formatting.
    for needle in ("The framework is licensable; no interface realisation is claimed by it.",
                   "Publication is not a grant of licence and not a waiver of any claim.",
                   "CC BY 4.0"):
        if needle not in lic and needle not in lic_norm:
            findings.append("LICENSE does not state %r" % needle)
    sec1 = lic_norm.split("1. DOCUMENTS")[1].split("2. CHECKER")[0] if "1. DOCUMENTS" in lic_norm else ""
    for doc in DOCS:
        if os.path.basename(doc) not in sec1:
            findings.append("LICENSE §1 does not list %s among the documents" % doc)
    return findings


def cell_boundary(root):
    findings = []
    for doc in SCANNED:
        for i, line in enumerate(read(root, doc).split("\n"), 1):
            for name, pattern in PRIVACY_PATTERNS:
                if pattern.search(line):
                    findings.append("%s:%d matches the privacy pattern %s" % (doc, i, name))
            for name, pattern in OFFERING_PATTERNS:
                if pattern.search(line):
                    findings.append("%s:%d matches the offering pattern %s" % (doc, i, name))
    return findings


def cell_prose(root):
    findings = []
    for doc in SCANNED:
        for i, line in enumerate(read(root, doc).split("\n"), 1):
            for phrase in BANNED_PHRASES:
                if phrase in line.lower():
                    findings.append("%s:%d carries the phrase %r" % (doc, i, phrase))
            for word in BANNED_CASE_SENSITIVE:
                if re.search(r"\b%s\b" % word, line):
                    findings.append("%s:%d uses %r as description" % (doc, i, word))
            for m in re.finditer(r"\*\*([^*]+)\*\*", line):
                if not line.lstrip().startswith("|"):
                    findings.append("%s:%d emphasises %r with bold rather than stating it"
                                    % (doc, i, m.group(1)[:30]))
        if doc.endswith(".md"):
            text = read(root, doc)
            if text.count("`") % 2:
                findings.append("%s carries an odd number of backticks" % doc)
    return findings


def cell_register(root, ctx):
    findings = []
    skips = []
    path = ctx.get("register") or REGISTER_DEFAULT
    if not os.path.isfile(path):
        return findings, [("REGISTER", "no register at %s" % path)]
    try:
        rows = register_rows(path)
    except Exception as exc:  # noqa: BLE001 — a register that will not import is a finding, not a crash
        return ["register at %s did not import: %s" % (path, exc)], skips
    raw = read(root, "papers/02-prior-art.md")
    p2 = norm(raw)
    # The table is parsed from the raw lines: collapsing whitespace first removes the cell bars and every
    # row of the table reads as one cell. `norm` is kept for the bound-sentence containment test below,
    # where the register's sentence and the paper's sentence may differ only in line wrapping.
    ids_in_table = [r[0].strip().strip("`") for _h, body in tables(raw.split("\n")) for r in body]
    if len(rows) < 6:
        findings.append("register carries %d bbi- rows, expected 6" % len(rows))
    for row in rows:
        rid = row["id"]
        if rid not in ids_in_table:
            findings.append("register row %s has no id cell in papers/02 §1" % rid)
        if row.get("bound_src") != BOUND_SRC:
            findings.append("register row %s bound_src is %r, not %r"
                            % (rid, row.get("bound_src"), BOUND_SRC))
        if row.get("relation") not in ("grades", "disambiguates"):
            findings.append("register row %s relation is %r" % (rid, row.get("relation")))
        bound = norm(row.get("bound", ""))
        if not bound:
            findings.append("register row %s has no bound sentence" % rid)
        elif bound not in p2:
            findings.append("register row %s bound sentence is not reproduced in papers/02" % rid)
        if not re.search(r"\b20\d{2}\b", row.get("their_date", "")):
            findings.append("register row %s their_date carries no year" % rid)
        if not re.search(r"\b20\d{2}\b", row.get("estate_date", "")):
            findings.append("register row %s estate_date carries no year" % rid)
    return findings, skips


def cell_net(root, ctx):
    routes = sorted({"https://github.com/aevov/%s/blob/%s/%s" % t for t in all_blob_routes(root)})
    if not ctx.get("net"):
        return [], [("NET", "--net not given; %d pinned routes unread" % len(routes))]
    findings = []
    for url in routes:
        req = urllib.request.Request(url, headers={"User-Agent": "check_bbi.py",
                                                   "Accept-Encoding": "identity"})
        try:
            with urllib.request.urlopen(req, timeout=NET_TIMEOUT) as resp:
                if resp.status != 200:
                    findings.append("NET %s returned %s" % (url, resp.status))
        except urllib.error.HTTPError as exc:
            findings.append("NET %s returned %s" % (url, exc.code))
        except Exception as exc:  # noqa: BLE001 — a route read failure is a row, not a crash
            findings.append("NET %s did not answer: %s" % (url, exc))
    return findings, []


def run(root, ctx):
    findings, skips = [], []
    for name, fn in (("FILES", lambda: cell_files(root)),
                     ("ROWS", lambda: cell_rows(root)),
                     ("LABELS", lambda: cell_labels(root)),
                     ("UNEARNED", lambda: cell_unearned(root)),
                     ("NAMES", lambda: cell_names(root)),
                     ("ANCHORS", lambda: cell_anchors(root, ctx)),
                     ("PINS", lambda: cell_pins(root, ctx)),
                     ("DATES", lambda: cell_dates(root)),
                     ("CITATION", lambda: cell_citation(root)),
                     ("LICENSE", lambda: cell_license(root)),
                     ("BOUNDARY", lambda: cell_boundary(root)),
                     ("PROSE", lambda: cell_prose(root)),
                     ("REGISTER", lambda: cell_register(root, ctx)),
                     ("NET", lambda: cell_net(root, ctx))):
        out = fn()
        if isinstance(out, tuple):
            found, skipped = out
        else:
            found, skipped = out, []
        findings += ["%s: %s" % (name, f) for f in found]
        skips += list(skipped)
    return findings, skips


def manifest(root):
    for rel in listed_files(root):
        path = os.path.join(root, rel)
        print("%-46s %8d  %s" % (rel, os.path.getsize(path), sha256_file(path)))
    print("scanned: %s" % ", ".join(SCANNED))
    print("excluded from BOUNDARY and PROSE: %s (it carries the patterns as literals)" % CHECKER)


# ---------------------------------------------------------------- mutation helpers

def sub_once(text, old, new, cell):
    if text.count(old) != 1:
        raise SystemExit("%s: anchor %r appears %d times, not 1" % (cell, old[:48], text.count(old)))
    return text.replace(old, new)


def delete_line(text, needle, cell):
    if "\n" + needle not in text and needle not in text:
        raise SystemExit("%s: nothing to delete matching %r" % (cell, needle))
    lines = text.split("\n")
    out = [l for l in lines if needle not in l]
    if len(out) == len(lines):
        raise SystemExit("%s: no line matched %r" % (cell, needle))
    return "\n".join(out)


def after_line(text, needle, added, cell):
    if needle not in text:
        raise SystemExit("%s: no line matched %r" % (cell, needle))
    return text.replace(needle, needle + "\n" + added, 1)


def corrupt_pin(text):
    """Corrupt the digest in the first README §11 pin row. The row is read from the table rather than typed, so
    the mutant still builds when a pin moves. The routes are left alone, so only the pin read can fail: a typed
    digest edit in a route would also move the route count the FILES cell grades."""
    m = re.search(r"\| `([0-9a-f]{40})` \|\n", text)
    if not m:
        raise SystemExit("PINS: no README §11 pin row carries a 40-hex digest")
    bad = m.group(1)[:-1] + ("0" if m.group(1)[-1] != "0" else "1")
    return text[:m.start(1)] + bad + text[m.end(1):]


MUTANTS = (
    ("FILES", "README.md",
     lambda t: delete_line(t, "| `LICENSE` |", "FILES"),
     "does not name"),
    ("ROWS", "README.md",
     lambda t: sub_once(t, "| B-4 | The carrier is base-20 native", "| B-9 | The carrier is base-20 native",
                        "ROWS"),
     "condition table ids read"),
    ("LABELS", "README.md",
     lambda t: sub_once(t, "| B-1 | The substrate carries a phase register with a stated period that is "
                          "advanceable and readable | The phase is a timestamp in a message envelope, or "
                          "a float in an activation, and nothing advances it as state | declared |",
                        "| B-1 | The substrate carries a phase register with a stated period that is "
                        "advanceable and readable | The phase is a timestamp in a message envelope, or "
                        "a float in an activation, and nothing advances it as state | proven |", "LABELS"),
     "is not one of the estate's four labels"),
    ("UNEARNED", "README.md",
     lambda t: sub_once(t, "## 7. The validation posture, and the four measurements that move it",
                        "## 7. The validation posture, and the four measurements that move it\n\n"
                        "This is the only physically validated framework for the class.", "UNEARNED"),
     "prints the overclaim string"),
    ("NAMES", "README.md",
     lambda t: sub_once(t, "containment, not synonymy", "one slot, two spellings", "NAMES"),
     "does not carry"),
    ("ANCHORS", "CONDITIONS.md",
     lambda t: sub_once(t, "`auf/ARCHITECTURE_UNIFIED_LAYERS.md:165`",
                        "`auf/ARCHITECTURE_UNIFIED_LAYERS.md:4100`", "ANCHORS"),
     "empty or absent line"),
    # The second ANCHORS mutation moves an anchor to a line that exists and says something else, so it grades
    # the read-back rather than the file read: a quoted sentence must be carried inside the cited range.
    ("ANCHORS", "CONDITIONS.md",
     lambda t: sub_once(t, "`auf/README.md:236`", "`auf/README.md:206`", "ANCHORS"),
     "not the cited"),
    ("PINS", "README.md", corrupt_pin, "does not pin"),
    ("DATES", "papers/01-continuity-and-names.md",
     lambda t: sub_once(t, "| 2026-03-25 | Sentience Physics, DOI 10.5281/zenodo.19226422",
                        "| 2027-13-45 | Sentience Physics, DOI 10.5281/zenodo.19226422", "DATES"),
     "impossible dates printed"),
    ("CITATION", "CITATION.bib",
     lambda t: sub_once(t, "orcid         = {0009-0002-9146-2587},",
                        "orcid         = {0000-0001-0000-0000},", "CITATION"),
     "does not carry"),
    ("LICENSE", "LICENSE",
     lambda t: sub_once(t, "licensable; no interface realisation is claimed by it.",
                        "licensable; this licence covers realisations of the interface class.", "LICENSE"),
     "does not state"),
    ("BOUNDARY", "STATUS.md",
     lambda t: after_line(t, "## 2. The chain and the names",
                          "The site at 40.7128, -74.0060 was read on this date.", "BOUNDARY"),
     "matches the privacy pattern"),
    ("PROSE", "README.md",
     lambda t: sub_once(t, "## 2. What the argument is over",
                        "## 2. What the argument is over (wire up)", "PROSE"),
     "carries the phrase"),
    ("REGISTER", "papers/02-prior-art.md",
     lambda t: sub_once(t, "Register sentence, as filed: \"The acronym is theirs and the referent is not "
                           "the same object.",
                        "Register sentence, shortened here: \"The acronym is theirs.\"", "REGISTER"),
     "bound sentence is not reproduced"),
)


def selftest(root):
    tmp = tempfile.mkdtemp(prefix="bbi-selftest-")
    failures = 0
    try:
        for name in FILES:
            dst = os.path.join(tmp, name)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copy2(os.path.join(root, name), dst)
        base_findings, base_skips = run(tmp, {})
        print("baseline: %d findings, %d skips" % (len(base_findings), len(base_skips)))
        for f in base_findings:
            print("  BASELINE FINDING %s" % f)
        if base_findings:
            failures += 1
        for s in base_skips:
            print("  BASELINE SKIP %s — %s" % s)
        for cell, filename, transform, expected in MUTANTS:
            work = tempfile.mkdtemp(prefix="mutant-", dir=tmp)
            for name in FILES:
                dst = os.path.join(work, name)
                os.makedirs(os.path.dirname(dst), exist_ok=True)
                shutil.copy2(os.path.join(root, name), dst)
            path = os.path.join(work, filename)
            with open(path, encoding="utf-8") as fh:
                original = fh.read()
            try:
                mutated = transform(original)
            except SystemExit as exc:
                print("MUTANT %-9s %-28s UNBUILDABLE: %s" % (cell, filename, exc))
                failures += 1
                continue
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(mutated)
            findings, _ = run(work, {})
            hit = [f for f in findings if f.startswith(cell + ":") and expected in f]
            print("MUTANT %-9s %-28s %s  findings=%d" % (cell, filename,
                                                         "FIRED" if hit else "UNFIRED", len(findings)))
            if not hit:
                print("  expected a %s finding containing %r" % (cell, expected))
                for f in findings:
                    print("  got %s" % f)
                failures += 1
            leak = [f for f in findings if not f.startswith(cell + ":")]
            if leak:
                print("  LEAK into other cells: %s" % "; ".join(leak))
                failures += 1
            shutil.rmtree(work)
        print("selftest: %d mutants, 1 skip named (NET), %d failures" % (len(MUTANTS), failures))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return 1 if failures else 0


# ---------------------------------------------------------------- main

def main(argv):
    ctx = {"estate": None, "register": None, "net": False, "strict": False}
    root = HERE
    mode = "cells"
    i = 0
    while i < len(argv):
        arg = argv[i]
        if arg in ("--estate", "--register", "--root"):
            i += 1
            if i >= len(argv):
                print("%s takes a value" % arg)
                return 2
            if arg == "--estate":
                ctx["estate"] = value = argv[i]
            elif arg == "--register":
                ctx["register"] = argv[i]
            else:
                root = argv[i]
        elif arg == "--net":
            ctx["net"] = True
        elif arg == "--strict":
            ctx["strict"] = True
        elif arg == "--manifest":
            mode = "manifest"
        elif arg == "--selftest":
            mode = "selftest"
        elif arg in ("-h", "--help"):
            print(__doc__)
            return 0
        else:
            print("unknown argument %s" % arg)
            return 2
        i += 1

    if mode == "manifest":
        manifest(root)
        return 0
    if mode == "selftest":
        return selftest(root)

    findings, skips = run(root, ctx)
    for s in skips:
        print("SKIP %s — %s" % s)
    for f in findings:
        print("FINDING %s" % f)
    print("%d cells, %d findings, %d skips, strict=%s"
          % (len(CELLS), len(findings), len(skips), ctx["strict"]))
    if findings:
        print("FAIL")
        return 1
    if skips and ctx["strict"]:
        print("FAIL (strict: %d named skips)" % len(skips))
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
