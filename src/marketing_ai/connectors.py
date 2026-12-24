"""Read-only Google marketing data connectors using operator-supplied OAuth tokens."""
import os
import re
from datetime import date
from urllib.parse import quote, urlsplit
from .research import request_json
from .providers import ProviderError


def _dates(start: str, end: str) -> None:
    if not all(isinstance(v, str) and re.fullmatch(r"\d{4}-\d{2}-\d{2}", v) for v in (start, end)):
        raise ValueError("Use ISO calendar dates")
    if date.fromisoformat(start) > date.fromisoformat(end):
        raise ValueError("Start date must precede end date")


def _headers(key: str) -> dict:
    if os.getenv("MARKETING_OFFLINE_ONLY") == "1":
        raise ValueError("External integrations disabled")
    token = os.getenv(key, "").strip()
    if not token:
        raise ProviderError("Missing environment variable: " + key)
    return {"Authorization": "Bearer " + token}


def ga4(property_id: str, start: str, end: str) -> dict:
    """Retrieve daily sessions, engagement, key events and revenue."""
    _dates(start, end)
    if not isinstance(property_id, str) or not re.fullmatch(r"\d{1,20}", property_id):
        raise ValueError("Use a numeric GA4 property ID")
    headers = _headers("GA4_ACCESS_TOKEN")
    response = request_json(
        "https://analyticsdata.googleapis.com/v1beta/properties/" + property_id + ":runReport",
        body={"dateRanges": [{"startDate": start, "endDate": end}],
              "dimensions": [{"name": "date"}],
              "metrics": [{"name": m} for m in ("sessions", "engagedSessions", "keyEvents", "totalRevenue")],
              "limit": "3660", "orderBys": [{"dimension": {"dimensionName": "date"}}]},
        headers=headers)
    return {"source": "Google Analytics Data API", "property_id": property_id,
            "start": start, "end": end, "report": response,
            "limitations": ["Check property currency, thresholding, sampling and rowCount before aggregating."]}


def search_console(site: str, start: str, end: str) -> dict:
    """Retrieve up to 250 query/page rows for an authorized property."""
    _dates(start, end)
    if not isinstance(site, str) or len(site) > 500:
        raise ValueError("Invalid Search Console property")
    if site.startswith("sc-domain:"):
        if not re.fullmatch(r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}", site[10:]):
            raise ValueError("Invalid domain property")
    else:
        u = urlsplit(site)
        if u.scheme not in ("https", "http") or not u.hostname or u.username or u.password or u.query or u.fragment:
            raise ValueError("Use a verified URL-prefix or sc-domain property")
    response = request_json(
        "https://searchconsole.googleapis.com/webmasters/v3/sites/" + quote(site, safe="") + "/searchAnalytics/query",
        body={"startDate": start, "endDate": end, "dimensions": ["query", "page"], "rowLimit": 250},
        headers=_headers("SEARCH_CONSOLE_ACCESS_TOKEN"))
    return {"source": "Search Console Search Analytics API", "site": site,
            "start": start, "end": end, "report": response,
            "limitations": ["Top rows only; anonymized queries and omitted rows may affect coverage."]}


def business_profile(account_id: str, location_id: str) -> dict:
    """Read public business information for a location the operator can access."""
    if not all(isinstance(v, str) and re.fullmatch(r"\d{1,30}", v) for v in (account_id, location_id)):
        raise ValueError("Use numeric account and location IDs")
    # The Business Information API addresses locations independently of accounts.
    response = request_json(
        "https://mybusinessbusinessinformation.googleapis.com/v1/locations/" + location_id,
        params={"readMask": "title,storefrontAddress,phoneNumbers,regularHours,categories,websiteUri"},
        headers=_headers("BUSINESS_PROFILE_ACCESS_TOKEN"))
    return {"source": "Google Business Profile Business Information API",
            "account_id_supplied": account_id, "location_id": location_id, "report": response,
            "limitations": ["Account/location association is not independently checked; no ranking or review data."]}
