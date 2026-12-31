#!/usr/bin/env python3
"""Refresh sourced election-calendar and published-poll datasets.\n\nRuns on push for validation and every six hours thereafter.

Sources:
- Global Election Index (CC BY 4.0): global national-election calendar.
- ADAFP Pan-African Polls (CC BY 4.0): published polling records for Africa.
Unavailable feeds never erase the last successful snapshot.
"""
import datetime as dt
import json
import pathlib
import sys
import urllib.parse
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[1]
UA = "ElectionWatch/2.0 (+https://github.com/a757757/Election-Watch; public research project)"
TODAY = dt.datetime.now(dt.timezone.utc).date()


def fetch_json(url, timeout=45):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as response:
        return json.load(response)


def rows_from(payload, keys):
    if isinstance(payload, list):
        return payload
    if isinstance(payload, dict):
        for key in keys:
            value = payload.get(key)
            if isinstance(value, list):
                return value
        for value in payload.values():
            if isinstance(value, dict):
                found = rows_from(value, keys)
                if found:
                    return found
    return []


def first(item, *keys):
    for key in keys:
        value = item.get(key) if isinstance(item, dict) else None
        if value not in (None, ""):
            return value
    return None


def save(path, payload):
    target = ROOT / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def refresh_elections():
    start = TODAY - dt.timedelta(days=45)
    end = TODAY + dt.timedelta(days=800)
    query = urllib.parse.urlencode({"from": start.isoformat(), "to": end.isoformat(), "full": "1"})
    url = "https://electionindex.org/v1/elections?" + query
    payload = fetch_json(url)
    raw = rows_from(payload, ("elections", "data", "items", "results"))
    if not raw:
        raise ValueError("Global Election Index response contained no election list")
    events = []
    for item in raw:
        if not isinstance(item, dict):
            continue
        date = first(item, "date", "election_date", "start_date", "polling_date")
        country = first(item, "country", "country_name", "countryName")
        title = first(item, "name", "title", "election", "type", "event")
        if not country or not (date or title):
            continue
        event_id = first(item, "id", "slug", "election_id")
        source = first(item, "url", "source_url", "election_url")
        status = first(item, "status", "date_status", "certainty")
        events.append({
            "id": str(event_id or f"{country}-{date}-{title}"),
            "country": country,
            "title": title or "Election",
            "date": str(date) if date else None,
            "status": status or "Listed by Global Election Index",
            "source_url": source or "https://electionindex.org/",
            "source_name": "Global Election Index",
            "last_seen": dt.datetime.now(dt.timezone.utc).isoformat(),
            "raw": item
        })
    if not events:
        raise ValueError("No usable election records found; previous snapshot preserved")
    save("data/elections.json", {
        "updated_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "source": "Global Election Index",
        "source_url": "https://electionindex.org/",
        "license": "CC BY 4.0",
        "attribution": "Global Election Index (electionindex.org)",
        "coverage_note": "National elections and referendums in the source dataset; not a guarantee of every local election worldwide.",
        "events": events
    })
    print(f"Saved {len(events)} election records")


def refresh_polls():
    # The open ADAFP feed currently documents pan-African election polls.
    all_rows = []
    for page in range(1, 31):
        url = "https://polls.adafp.org/api/v1/polls?" + urllib.parse.urlencode({"page": page})
        payload = fetch_json(url)
        batch = rows_from(payload, ("polls", "data", "items", "results"))
        if not batch:
            if page == 1:
                raise ValueError("ADAFP poll API returned no poll list")
            break
        all_rows.extend(x for x in batch if isinstance(x, dict))
        meta = payload.get("pagination", {}) if isinstance(payload, dict) else {}
        if isinstance(meta, dict) and meta.get("last_page") and page >= int(meta["last_page"]):
            break
    if not all_rows:
        raise ValueError("No poll records found; previous snapshot preserved")
    polls = []
    for item in all_rows:
        polls.append({
            "id": str(first(item, "id", "poll_id") or len(polls) + 1),
            "country": first(item, "country", "country_name", "country_code"),
            "pollster": first(item, "pollster", "polling_organisation", "organization", "organisation"),
            "field_start": first(item, "field_start", "start_date", "fieldwork_start", "date_start"),
            "field_end": first(item, "field_end", "end_date", "fieldwork_end", "date_end"),
            "published_at": first(item, "published_at", "publication_date", "date"),
            "sample_size": first(item, "sample_size", "sample", "n"),
            "sponsor": first(item, "sponsor", "commissioned_by"),
            "question": first(item, "question", "subject", "title"),
            "source_url": first(item, "url", "source_url", "link") or "https://polls.adafp.org/",
            "source_name": "ADAFP Pan-African Polls",
            "results": first(item, "results", "options", "responses") or [],
            "raw": item
        })
    save("data/polls.json", {
        "updated_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "source": "ADAFP Pan-African Polls",
        "source_url": "https://polls.adafp.org/",
        "license": "CC BY 4.0",
        "attribution": "ADAFP Pan-African Polls and Elections Data Platform",
        "coverage_note": "Pan-African dataset. Voting-intention polling coverage is limited and is not a global polling feed.",
        "polls": polls
    })
    print(f"Saved {len(polls)} poll records")


def main():
    failures = []
    for name, fn in (("elections", refresh_elections), ("polls", refresh_polls)):
        try:
            fn()
        except Exception as exc:
            failures.append(f"{name}: {exc}")
            print(f"WARNING: {name} refresh failed; retaining prior data: {exc}", file=sys.stderr)
    if failures:
        print("Some sources were unavailable: " + "; ".join(failures), file=sys.stderr)
    # Do not fail the entire workflow if one independent provider is temporarily down.
    # The workflow commits any successful source updates.
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
