"""Explicit opt-in CLI for read-only marketing connectors."""
import argparse
import json
from .connectors import ga4, search_console, business_profile
from .providers import ProviderError
from .normalization import ga4_analysis, search_analysis, business_analysis


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--consent", action="store_true", help="Authorize sending request parameters to Google")
    p.add_argument("--analyze", action="store_true", help="Include normalized analysis of retrieved evidence")
    sub = p.add_subparsers(dest="source", required=True)
    for name, field in (("ga4", "property_id"), ("search-console", "site")):
        s = sub.add_parser(name)
        s.add_argument(field)
        s.add_argument("start")
        s.add_argument("end")
    s = sub.add_parser("business-profile")
    s.add_argument("account_id")
    s.add_argument("location_id")
    args = p.parse_args()
    if not args.consent:
        p.error("--consent is required")
    try:
        if args.source == "ga4":
            report = ga4(args.property_id, args.start, args.end)
        elif args.source == "search-console":
            report = search_console(args.site, args.start, args.end)
        else:
            report = business_profile(args.account_id, args.location_id)
        if args.analyze:
            report["analysis"] = {"ga4": ga4_analysis, "search-console": search_analysis, "business-profile": business_analysis}[args.source](report)
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 0
    except (ProviderError, ValueError, TypeError, KeyError, AttributeError, OverflowError):
        p.exit(1, "Connector failed: check credentials, permissions and input.\n")


if __name__ == "__main__":
    raise SystemExit(main())
