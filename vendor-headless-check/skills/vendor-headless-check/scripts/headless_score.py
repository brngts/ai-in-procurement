#!/usr/bin/env python3
"""Headless score for a vendor platform. The numbers come from here, never from the model.

Usage:
  headless_score.py actions.csv signals.csv [--include-delete] [--out report.md]

actions.csv columns:
  object,action,api,mcp,api_source,mcp_source,note
  api / mcp: yes | partial | no | unknown
signals.csv columns:
  signal,value,source,note
  platform signals: api_auth, same_api, mcp
  checks for the other parts (yes | partial | no | unknown | na, see SKILL.md):
    events: webhooks, webhook_setup_api, webhook_signed, webhook_retries
    automation: unattended_auth, scopes, attachments, pagination, filtering, rate_limits,
                custom_fields_inline
    developer experience: modern_api, open_spec, getting_started, self_serve_auth, sandbox,
                examples, errors, ai_readable_docs, docs_access

Formula (fixed, the same for every vendor):
  points per action: yes = 1, partial = 0.5, no = 0, unknown = 0
  API score      = API points / number of scored actions
  MCP score      = MCP points / number of scored actions
  MCP, checked   = MCP points / actions whose MCP answer is documented (unknowns left out)
  Coverage       = headless score: per action the better of API and MCP, summed / scored actions
  Best case      = the same, if every "unknown" turned out to be "yes"
                   (when the vendor has no MCP server, MCP unknowns stay at 0)
  Each other part = its checks: yes/public = 1, partial/partly_login = 0.5,
                   no/login/unknown = 0, "na" left out; points / checks counted
  Overall score  = 50% coverage + 20% automation + 10% events + 20% developer experience
  Delete actions are shown but not scored, unless --include-delete.
"""
import argparse
import csv
import sys

POINTS = {"yes": 1.0, "partial": 0.5, "no": 0.0, "unknown": 0.0}
READ_ACTIONS = {"read", "list", "view", "search", "get", "export", "download"}
SIGNAL_VALUES = {
    "api_auth": {"oauth", "api_key", "oauth_and_api_key", "user_login", "none", "unknown"},
    "webhooks": {"yes", "partial", "no", "unknown"},
    "same_api": {"yes", "partial", "no", "unknown"},
    "mcp": {"official_remote", "official_local", "official", "community", "none", "unknown"},
    "docs_access": {"public", "partly_login", "login", "unknown"},
}
PARTS = {
    "events": {
        "title": "Events (webhooks)",
        "why": "The vendor tells your systems the moment something happens, instead of your side asking every few hours.",
        "weight": 0.10,
        "checks": {
            "webhooks": "Webhooks for the main business objects (partly = only a few events)",
            "webhook_setup_api": "Webhooks can be set up through the API, not only in the admin screen",
            "webhook_signed": "Webhook messages are signed, so you can check they really come from the vendor",
            "webhook_retries": "Failed webhook deliveries are retried",
        },
    },
    "automation": {
        "title": "Built for automation",
        "why": "Decides whether a robot can run unattended, safely, on real volumes.",
        "weight": 0.20,
        "checks": {
            "unattended_auth": "Works without a person logging in: API key, OAuth client credentials or service account",
            "scopes": "Access can be limited to what the automation needs (scopes or roles per key)",
            "attachments": "Files such as contracts or invoices can be uploaded and downloaded by API",
            "pagination": "Long lists come in documented pages",
            "filtering": "Lists can be filtered, including 'changed since'",
            "rate_limits": "Rate limits are published and the response says when to retry",
            "custom_fields_inline": "Custom fields can be set in the same call that creates the record",
        },
    },
    "devx": {
        "title": "Developer experience",
        "why": "Decides how many days it takes to build and how often it breaks.",
        "weight": 0.20,
        "checks": {
            "modern_api": "REST/JSON or GraphQL for the scored actions (partly = SOAP/XML for some of them)",
            "open_spec": "Machine-readable spec you can download (OpenAPI or GraphQL schema)",
            "getting_started": "Getting-started guide that ends in a first working call",
            "self_serve_auth": "An admin can create the API key or OAuth client in the product, no ticket",
            "sandbox": "Test environment you can use (partly = on request or paid)",
            "examples": "Request and response examples on the reference pages",
            "errors": "Error format and error codes documented",
            "ai_readable_docs": "Docs an AI can read: llms.txt, Markdown pages or a docs MCP",
            "docs_access": "API docs are public, no login needed",
        },
    },
}
WEIGHT_COVERAGE = 0.50
COVERAGE_WHY = "Decides whether each step can be done without logging in at all."
CHECK_VALUES = {"yes", "partial", "no", "unknown", "na"}
for _part in PARTS.values():
    for _name in _part["checks"]:
        if _name not in SIGNAL_VALUES:
            SIGNAL_VALUES[_name] = CHECK_VALUES
SIGNAL_VALUES["webhooks"] = CHECK_VALUES
CHECK_POINTS = {"yes": 1.0, "partial": 0.5, "no": 0.0, "unknown": 0.0,
                "public": 1.0, "partly_login": 0.5, "login": 0.0}
ALL_CHECKS = {name for part in PARTS.values() for name in part["checks"]}
VALUE_LABELS = {
    "oauth": "OAuth", "api_key": "API key", "oauth_and_api_key": "OAuth and API key",
    "user_login": "Only a user's login", "none": "None", "unknown": "Not documented",
    "yes": "Yes", "partial": "Partly", "no": "No",
    "official_remote": "Official, hosted by the vendor", "official_local": "Official, runs on your computer",
    "official": "Official (hosting not stated)",
    "community": "Community-built only", "public": "Public", "partly_login": "Partly behind a login",
    "login": "Behind a login", "na": "Does not apply",
}


def clean(value):
    return (value or "").strip().lower()


def load_actions(path, include_delete):
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        sys.exit("actions.csv has no rows.")
    problems = []
    for i, row in enumerate(rows, start=2):
        for col in ("api", "mcp"):
            row[col] = clean(row.get(col))
            if row[col] not in POINTS:
                problems.append(f"line {i}: {col} is '{row[col]}', use yes, partial, no or unknown")
        for col, src in (("api", "api_source"), ("mcp", "mcp_source")):
            if row[col] in ("yes", "partial", "no") and not (row.get(src) or "").strip():
                problems.append(f"line {i}: {col} = {row[col]} needs a link in {src}")
        row["action"] = clean(row.get("action"))
        row["object"] = (row.get("object") or "").strip()
        row["scored"] = include_delete or row["action"] != "delete"
    if problems:
        sys.exit("Fix actions.csv first:\n  " + "\n  ".join(problems))
    return rows


def load_signals(path):
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    signals = {}
    problems = []
    for row in rows:
        name, value = clean(row.get("signal")), clean(row.get("value"))
        if name not in SIGNAL_VALUES:
            problems.append(f"unknown signal '{name}'")
            continue
        if value not in SIGNAL_VALUES[name]:
            problems.append(f"{name} is '{value}', use one of {', '.join(sorted(SIGNAL_VALUES[name]))}")
        if name in ALL_CHECKS and name != "docs_access" and value in ("yes", "partial", "no") and not (row.get("source") or "").strip():
            problems.append(f"{name} = {value} needs a link in source")
        signals[name] = {"value": value, "source": (row.get("source") or "").strip(),
                         "note": (row.get("note") or "").strip()}
    for name in SIGNAL_VALUES:
        signals.setdefault(name, {"value": "unknown", "source": "", "note": "not checked"})
    if problems:
        sys.exit("Fix signals.csv first:\n  " + "\n  ".join(problems))
    return signals


def pct(part, whole):
    return round(100 * part / whole) if whole else 0


def score(rows, no_mcp=False):
    scored = [r for r in rows if r["scored"]]
    n = len(scored)
    api = sum(POINTS[r["api"]] for r in scored)
    mcp = sum(POINTS[r["mcp"]] for r in scored)
    both = sum(max(POINTS[r["api"]], POINTS[r["mcp"]]) for r in scored)
    best = sum(max(1.0 if r["api"] == "unknown" else POINTS[r["api"]],
                   1.0 if r["mcp"] == "unknown" and not no_mcp else POINTS[r["mcp"]]) for r in scored)
    mcp_known = [r for r in scored if r["mcp"] != "unknown"]
    return {
        "n": n, "api": pct(api, n), "mcp": pct(mcp, n), "headless": pct(both, n),
        "best": pct(best, n), "mcp_known_n": len(mcp_known),
        "mcp_checked": pct(sum(POINTS[r["mcp"]] for r in mcp_known), len(mcp_known)),
        "api_unknown": sum(r["api"] == "unknown" for r in scored),
        "mcp_unknown": sum(r["mcp"] == "unknown" for r in scored),
    }


def part_score(signals, part):
    counted = [CHECK_POINTS[signals[name]["value"]] for name in PARTS[part]["checks"]
               if signals[name]["value"] != "na"]
    return pct(sum(counted), len(counted)), len(counted)


def overall(s, signals):
    total = WEIGHT_COVERAGE * s["headless"]
    for part in PARTS:
        total += PARTS[part]["weight"] * part_score(signals, part)[0]
    return round(total)


def certainty(s, signals):
    levels = ["Low", "Medium", "High"]
    spread = s["best"] - s["headless"]
    if spread <= 10:
        level = 2
    elif spread <= 25:
        level = 1
    else:
        level = 0
    reasons = [f"the unknowns could move the headless score by {spread} points"]
    if signals["docs_access"]["value"] != "public":
        level -= 1
        reasons.append("some docs need a login, so they could not be read")
    if s["n"] < 8:
        level -= 1
        reasons.append(f"only {s['n']} actions listed (aim for 15 to 40)")
    return levels[max(level, 0)], reasons


def is_write(row):
    return row["action"] not in READ_ACTIONS


def red_flags(rows, s, signals):
    flags = []
    scored = [r for r in rows if r["scored"]]
    writes = [r for r in scored if is_write(r)]
    mcp_value = signals["mcp"]["value"]
    mcp_unknown = sum(r["mcp"] == "unknown" for r in scored)
    mcp_mostly_known = mcp_unknown <= 0.25 * len(scored)
    if mcp_value == "none":
        flags.append("No MCP server. Your AI tool can't connect to it directly.")
    elif mcp_value != "unknown" and scored and all(r["mcp"] == "no" for r in scored):
        flags.append("The MCP server can't do any of the listed actions. It is probably search or help docs only.")
    elif mcp_value != "unknown" and writes and all(r["mcp"] == "no" for r in writes):
        flags.append("Read-only MCP: it can look things up but can't create, change or approve anything.")
    if mcp_value.startswith("official") and mcp_unknown > 0.5 * len(scored):
        flags.append("The MCP server's tools are not published. Ask for the full tool list before you rely on it.")
    if mcp_value == "community":
        flags.append("The only MCP server is a community one. Nobody at the vendor maintains it.")
    if writes and all(r["api"] == "no" for r in writes):
        flags.append("Read-only API: nothing can be created or changed without logging in.")
    crud = {"create", "read", "update", "delete"}
    steps = [r for r in writes if r["action"] not in crud]
    stuck = [f"{r['object'].lower()}: {r['action']}" for r in steps
             if r["api"] == "no" and r["mcp"] in ("no", "unknown") or r["mcp"] == "no" and r["api"] == "no"]
    unclear = [f"{r['object'].lower()}: {r['action']}" for r in steps
               if r["api"] not in ("yes", "partial") and r["mcp"] not in ("yes", "partial")
               and f"{r['object'].lower()}: {r['action']}" not in stuck]
    if stuck:
        flags.append("Workflow steps that still need someone to log in: " + "; ".join(stuck) + ".")
    if unclear:
        flags.append("Workflow steps with no documented way to do them headless: " + "; ".join(unclear) + ".")
    if s["api"] - s["mcp"] >= 30 and mcp_value not in ("none", "unknown") and mcp_mostly_known:
        flags.append(f"The MCP server does much less than the API ({s['mcp']}% vs {s['api']}%).")
    if signals["webhooks"]["value"] in ("no", "unknown"):
        flags.append("No documented webhooks. Your side has to keep checking for changes and is always late.")
    if signals["api_auth"]["value"] in ("user_login", "none", "unknown"):
        flags.append("No documented OAuth or API key. Shared logins are a security risk.")
    if signals["docs_access"]["value"] == "login":
        flags.append("The API docs need a customer login. You can't check before you buy, so ask for them.")
    if signals["same_api"]["value"] == "no":
        flags.append("The vendor's own product does not run on the public API. New features reach you late.")
    if signals["modern_api"]["value"] == "no":
        flags.append("Old-style SOAP/XML API only. Every integration costs more to build and to maintain.")
    elif signals["modern_api"]["value"] == "partial":
        flags.append("Part of the API is old-style SOAP/XML. Some actions need a second, harder API.")
    if signals["custom_fields_inline"]["value"] == "no":
        flags.append("Custom fields need extra API calls after the record is created.")
    if signals["unattended_auth"]["value"] in ("no", "unknown"):
        flags.append("No documented way to run without a person logging in. Automations would break when that person leaves.")
    if signals["rate_limits"]["value"] in ("no", "unknown"):
        flags.append("Rate limits are not published. Bulk jobs may be cut off without warning.")
    if signals["sandbox"]["value"] in ("no", "unknown"):
        flags.append("No documented test environment. You would test against live data.")
    if s["best"] - s["headless"] >= 30:
        flags.append(f"Too much is unknown: the score could be anywhere from {s['headless']}% to {s['best']}%.")
    return flags


def mark(value):
    return {"yes": "Yes", "partial": "Partly", "no": "No", "unknown": "?"}[value]


def link(value, url):
    return f"[{mark(value)}]({url})" if url.strip() else mark(value)


def report(rows, signals, s):
    level, reasons = certainty(s, signals)
    total = overall(s, signals)
    mcp_unknown_cell = f"{s['mcp_unknown']} of {s['n']} actions"
    if signals["mcp"]["value"] == "none":
        mcp_cell, mcp_unknown_cell = "No MCP server", ""
    elif s["mcp_unknown"] == 0:
        mcp_cell = f"{s['mcp']}%"
    elif s["mcp_known_n"]:
        mcp_cell = (f"{s['mcp']}% ({s['mcp_checked']}% of the {s['mcp_known_n']} actions "
                    "with a documented answer)")
    else:
        mcp_cell = "Unknown (the tools are not published, so no action could be checked)"
    out = []
    out.append("## Score\n")
    out.append("| Part | Score | Weight | Why it matters |")
    out.append("|---|---|---|---|")
    out.append(f"| **Overall** | **{total}%** | | |")
    out.append(f"| Coverage (headless: API or MCP) | {s['headless']}% | {round(WEIGHT_COVERAGE*100)}% | {COVERAGE_WHY} |")
    for part, info in PARTS.items():
        sc, n = part_score(signals, part)
        out.append(f"| {info['title']} | {sc}% | {round(info['weight']*100)}% | {info['why']} |")
    out.append("")
    out.append("### Coverage in detail\n")
    out.append("| | Score | Not documented |")
    out.append("|---|---|---|")
    out.append(f"| Through the API | {s['api']}% | {s['api_unknown']} of {s['n']} actions |")
    out.append(f"| Through the MCP server | {mcp_cell} | {mcp_unknown_cell} |")
    out.append(f"| Best case, if every unknown is a yes | {s['best']}% | |")
    out.append(f"| Certainty | {level} | |")
    out.append("")
    out.append(f"{s['n']} actions scored. Yes = 1 point, partly = 0.5, no or unknown = 0. "
               "An MCP action whose tools are not published counts as unknown, shown in the last column. "
               "Certainty: " + "; ".join(reasons) + ".\n")
    for part, info in PARTS.items():
        sc, n = part_score(signals, part)
        out.append(f"### {info['title']}: {sc}%\n")
        out.append("| Check | Finding | Source |")
        out.append("|---|---|---|")
        for key, label in info["checks"].items():
            sig = signals[key]
            src = f"[link]({sig['source']})" if sig["source"] else ""
            finding = VALUE_LABELS.get(sig["value"], sig["value"]) + (f" ({sig['note']})" if sig["note"] else "")
            out.append(f"| {label} | {finding} | {src} |")
        out.append("")

    out.append("## By business object\n")
    out.append("| Object | Actions | API | MCP | Headless |")
    out.append("|---|---|---|---|---|")
    objects = []
    for r in rows:
        if r["object"] not in objects:
            objects.append(r["object"])
    for obj in objects:
        sub = [r for r in rows if r["object"] == obj and r["scored"]]
        if not sub:
            continue
        sc = score([dict(r) for r in sub])
        out.append(f"| {obj} | {sc['n']} | {sc['api']}% | {sc['mcp']}% | {sc['headless']}% |")
    out.append("")

    out.append("## Every action\n")
    out.append("| Object | Action | API | MCP | Note |")
    out.append("|---|---|---|---|---|")
    for r in rows:
        action = r["action"] if r["scored"] else f"{r['action']} (not scored)"
        out.append(f"| {r['object']} | {action} | {link(r['api'], r.get('api_source') or '')} | "
                   f"{link(r['mcp'], r.get('mcp_source') or '')} | {(r.get('note') or '').strip()} |")
    out.append("")

    gaps = [r for r in rows if r["scored"] and r["api"] in ("no", "unknown") and r["mcp"] in ("no", "unknown")]
    if gaps:
        out.append("## Needs a login today (or not documented)\n")
        for r in gaps:
            why = "not possible, the API docs say no" if r["api"] == "no" else "not documented"
            out.append(f"- {r['object']}: {r['action']} ({why})")
        out.append("")

    out.append("## Platform signals\n")
    out.append("| Signal | Finding | Source |")
    out.append("|---|---|---|")
    labels = {"api_auth": "API sign-in", "same_api": "Vendor uses its own public API",
              "mcp": "MCP server"}
    for key, label in labels.items():
        sig = signals[key]
        src = f"[link]({sig['source']})" if sig["source"] else ""
        finding = VALUE_LABELS.get(sig["value"], sig["value"]) + (f" ({sig['note']})" if sig["note"] else "")
        out.append(f"| {label} | {finding} | {src} |")
    out.append("")

    flags = red_flags(rows, s, signals)
    out.append("## Red flags\n")
    out.extend(f"- {f}" for f in flags) if flags else out.append("- None found.")
    out.append("")
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("actions")
    ap.add_argument("signals")
    ap.add_argument("--include-delete", action="store_true")
    ap.add_argument("--out")
    args = ap.parse_args()
    rows = load_actions(args.actions, args.include_delete)
    signals = load_signals(args.signals)
    s = score(rows, no_mcp=signals["mcp"]["value"] == "none")
    text = report(rows, signals, s)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
