"""Analyze supplied HTML without making network requests."""
from html.parser import HTMLParser


class Page(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.title = ""
        self.description = ""
        self.h1_count = 0
        self.images = 0
        self.missing_alt = 0
        self.in_title = False
        self.canonicals = []
        self.robots = []
        self.viewport = False
        self.links = 0
        self.structured_data_blocks = 0

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        data = dict(attrs)
        if tag == "title":
            self.in_title = True
        elif tag == "meta" and (data.get("name") or "").lower() == "description":
            self.description = data.get("content") or ""
        elif tag == "link" and "canonical" in (data.get("rel") or "").lower().split():
            self.canonicals.append(data.get("href") or "")
        elif tag == "meta" and (data.get("name") or "").lower() == "robots":
            self.robots.append(data.get("content") or "")
        elif tag == "meta" and (data.get("name") or "").lower() == "viewport":
            self.viewport = bool(data.get("content"))
        elif tag == "a" and data.get("href"):
            self.links += 1
        elif tag == "script" and (data.get("type") or "").lower() == "application/ld+json":
            self.structured_data_blocks += 1
        elif tag == "h1":
            self.h1_count += 1
        elif tag == "img":
            self.images += 1
            self.missing_alt += int("alt" not in data or data["alt"] is None)

    def handle_endtag(self, tag: str) -> None:
        if tag == "title":
            self.in_title = False

    def handle_data(self, data: str) -> None:
        if self.in_title:
            self.title += data


def analyze(html: str, *, allow_empty: bool = False, technical: bool = False) -> dict:
    if not isinstance(html, str) or (not allow_empty and not html.strip()):
        raise ValueError("HTML is required")
    page = Page()
    page.feed(html)
    page.close()
    findings = []
    if not page.title.strip():
        findings.append("Add a descriptive title.")
    if not page.description.strip():
        findings.append("Add a meta description.")
    if page.h1_count != 1:
        findings.append("Review the main heading structure.")
    if page.missing_alt:
        findings.append("Review images missing alt attributes.")
    result = {"title": page.title.strip(), "description": page.description,
            "h1_count": page.h1_count, "images": page.images,
            "missing_alt": page.missing_alt, "findings": findings}
    if technical:
        result["technical"] = {"canonicals": page.canonicals, "robots_meta": page.robots,
                               "viewport_present": page.viewport, "link_count": page.links,
                               "json_ld_blocks": page.structured_data_blocks,
                               "title_length": len(page.title.strip()),
                               "description_length": len(page.description.strip()),
                               "limitations": "Supplied HTML only; no crawl, HTTP headers, rendered DOM or schema validation."}
    return result
