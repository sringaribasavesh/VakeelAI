"""
clause_segmenter.py - Enhanced: detects 25+ clause types
"""
import re
from app.services.pdf_parser import extract_text

KNOWN_TITLES = [
    # Core contract clauses
    "confidentiality", "non-disclosure", "nda",
    "termination", "term", "duration", "expiry",
    "indemnity", "indemnification",
    "arbitration", "dispute resolution", "mediation", "conciliation",
    "governing law", "jurisdiction", "applicable law",
    "intellectual property", "ip ownership", "copyright", "patent", "trademark",
    "payment", "compensation", "fees", "remuneration", "salary", "wages",
    "limitation of liability", "liability cap",
    "warranty", "warranties", "representations", "guarantee",
    "assignment", "transfer of rights",
    "force majeure", "act of god",
    "non-compete", "non-solicitation", "non-circumvention",
    "renewal", "auto-renewal", "extension",
    "notice", "notices", "notifications",
    "amendment", "modification", "variation",
    "entire agreement", "merger clause",
    "severability", "separability",
    "waiver",
    "definitions", "interpretation",
    "recitals", "background", "whereas",
    "scope of work", "scope of services", "deliverables",
    "data protection", "data privacy", "personal data", "gdpr", "dpdp",
    "audit rights", "inspection",
    "insurance",
    "subcontracting", "subcontractor",
    "change of control",
    "penalties", "liquidated damages",
    "representations and warranties",
    "conditions precedent",
    "dispute", "legal proceedings",
    "obligations", "responsibilities",
    "rights and remedies",
    "parties", "introduction",
    "commencement", "effective date",
    "survival",
    "counterparts", "execution",
    "confidential information",
    "exclusivity", "exclusion",
    "price", "pricing", "cost",
    "taxes", "gst", "tds",
    "refund", "cancellation",
    "governing language",
    "third party", "third-party",
    "miscellaneous", "general provisions",
]

_HEADING_RE = re.compile(
    r"^(?:"
    r"\d+(?:\.\d+)*[.)]\s+"
    r"|(?:article|section|clause|schedule|annexure|exhibit)\s+\w+[.):]?\s*"
    r"|(?:" + "|".join(re.escape(t) for t in KNOWN_TITLES) + r")[\s:.-]"
    r")",
    re.IGNORECASE | re.MULTILINE,
)

_STRONG_HEADING_RE = re.compile(
    r"^(?:\d+(?:\.\d+)*[.)]\s+|(?:article|section|clause)\s+)",
    re.IGNORECASE,
)


def _is_heading(line: str) -> bool:
    stripped = line.strip()
    if len(stripped) < 3 or len(stripped) > 150:
        return False
    if stripped.isupper() and 5 < len(stripped) < 80:
        return True
    return bool(_HEADING_RE.match(stripped))


def _extract_title(line: str) -> str:
    title = line.strip()
    title = re.sub(r"^[\d.]+\s*", "", title)
    title = re.sub(r"^(?:article|section|clause)\s+\w+\s*[.:-]?\s*", "", title, flags=re.IGNORECASE)
    title = re.sub(r"[:.-]+$", "", title)
    return title.strip()[:100] or line.strip()[:100]


def segment_clauses(file_path: str) -> list:
    pages = extract_text(file_path)

    lines_with_page = []
    for page_info in pages:
        for line in page_info["text"].splitlines():
            lines_with_page.append((line, page_info["page"]))

    clauses       = []
    current_title = "Preamble / Introduction"
    current_lines = []
    current_page  = lines_with_page[0][1] if lines_with_page else 1
    idx           = 1

    for line, page in lines_with_page:
        if _is_heading(line) and len(line.strip()) > 3:
            body = "\n".join(current_lines).strip()
            if len(body) > 30:
                clauses.append({
                    "index": idx,
                    "title": current_title,
                    "text":  body,
                    "page":  current_page,
                })
                idx += 1
            current_title = _extract_title(line)
            current_lines = []
            current_page  = page
        else:
            current_lines.append(line)

    body = "\n".join(current_lines).strip()
    if len(body) > 30:
        clauses.append({
            "index": idx,
            "title": current_title,
            "text":  body,
            "page":  current_page,
        })

    if len(clauses) <= 2:
        clauses = _paragraph_fallback(pages)

    return clauses


def _paragraph_fallback(pages: list) -> list:
    clauses = []
    idx     = 1
    for page_info in pages:
        paragraphs = re.split(r"\n{2,}", page_info["text"])
        for para in paragraphs:
            para = para.strip()
            if len(para) < 40:
                continue
            first_line = para.splitlines()[0][:100]
            clauses.append({
                "index": idx,
                "title": first_line,
                "text":  para,
                "page":  page_info["page"],
            })
            idx += 1
    return clauses
