#!/usr/bin/env python3
"""Import comparable party-manifesto policy-emphasis data from the Manifesto Project.

This is NOT a universal database of politicians' personal opinions. It reports
human-coded shares of manifesto text by topic. It only covers countries/parties
included in the Manifesto Project dataset. An API key is required.
"""
import csv
import datetime as dt
import io
import json
import os
import pathlib
import re
import sys
import urllib.parse
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[1]
BASE = "https://manifesto-project.wzb.eu/api/v1/"
API_KEY = os.environ.get("MANIFESTO_API_KEY", "").strip()
DATASET = os.environ.get("MANIFESTO_DATASET", "MPDS2026a")
SOURCE = "https://manifesto-project.wzb.eu/datasets"


def request(url, key=None):
    headers = {"User-Agent": "ElectionWatch/2.0 (+https://github.com/a757757/Election-Watch)",
               "Accept": "application/json, text/csv, */*"}
    if key:
        headers["API_KEY"] = key
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=90) as response:
        return response.read()


def parse_api_csv(raw):
    text = raw.decode("utf-8-sig")
    if text.lstrip().startswith("{"):
        payload = json.loads(text)
        if isinstance(payload, dict):
            encoded = payload.get("content") or payload.get("data")
            if isinstance(encoded, str):
                import base64
                try:
                    text = base64.b64decode(encoded).decode("utf-8-sig")
                except Exception:
                    text = encoded
            elif isinstance(encoded, list):
                return encoded
            else:
                raise ValueError("Manifesto API returned JSON without a CSV content field")
    return list(csv.DictReader(io.StringIO(text)))


def norm(s):
    return re.sub(r"[^a-z0-9]", "", str(s or "").lower())


def as_float(v):
    try:
        x = float(str(v).replace(",", "."))
        return x if x == x else None
    except (TypeError, ValueError):
        return None


def load_categories(key):
    url = BASE + "get_core_codebook?" + urllib.parse.urlencode({"key": DATASET, "kind": "categories"})
    try:
        payload = json.loads(request(url, key))
    except Exception as exc:
        print("Category codebook unavailable; numeric codes will be shown:", exc, file=sys.stderr)
        return {}
    candidates = payload.get("categories", payload.get("data", payload)) if isinstance(payload, dict) else payload
    mapping = {}
    if isinstance(candidates, list):
        for item in candidates:
            if isinstance(item, dict):
                code = item.get("code") or item.get("category") or item.get("id")
                label = item.get("label") or item.get("name") or item.get("description")
                if code and label:
                    mapping[str(code)] = str(label)
    elif isinstance(candidates, dict):
        for code, item in candidates.items():
            if isinstance(item, dict):
                label = item.get("label") or item.get("name") or item.get("description")
            else:
                label = item
            if label:
                mapping[str(code)] = str(label)
    return mapping


def main():
    if not API_KEY:
        print("MANIFESTO_API_KEY is not configured; skipping policy import without failing the workflow.")
        return 0

    url = BASE + "get_core?" + urllib.parse.urlencode({"key": DATASET, "raw": "true"})
    raw = request(url, API_KEY)
    rows = parse_api_csv(raw)
    if not rows:
        raise ValueError("Manifesto Project returned no manifesto records")

    categories = load_categories(API_KEY)
    countries = json.loads((ROOT / "data/countries.json").read_text(encoding="utf-8"))
    records = []
    found = set()
    for row in rows:
        country = row.get("countryname") or row.get("country_name")
        party = row.get("partyname") or row.get("party_name")
        if not country or not party:
            continue
        found.add(norm(country))
        date = row.get("edate") or row.get("date") or row.get("election_date")
        date = str(date or "")
        if len(date) == 6 and date.isdigit():
            date = date[:4] + "-" + date[4:]
        elif len(date) == 4 and date.isdigit():
            date = date
        topic_values = []
        for key, value in row.items():
            if not re.fullmatch(r"per\d+[A-Za-z]?", str(key), re.I):
                continue
            amount = as_float(value)
            if amount is None or amount <= 0:
                continue
            code = re.sub(r"^per", "", str(key), flags=re.I)
            topic_values.append({
                "code": code,
                "topic": categories.get(code, categories.get("per" + code, "Manifesto category " + code)),
                "share_percent": round(amount, 3)
            })
        topic_values.sort(key=lambda x: x["share_percent"], reverse=True)
        if not topic_values:
            continue
        records.append({
            "country": country,
            "party": party,
            "election_date": date or None,
            "manifesto_id": row.get("manifesto_id") or row.get("manifesto") or None,
            "dataset_version": DATASET,
            "fact_type": "manifesto_emphasis",
            "description": "Human-coded share of manifesto quasi-sentences assigned to each policy category. This measures topic emphasis in this party manifesto; it is not proof of a personal belief, a promise to implement the policy, or a voting record.",
            "topics": topic_values[:12],
            "source_name": "Manifesto Project Main Dataset",
            "source_url": SOURCE
        })

    if not records:
        raise ValueError("No usable party manifesto category records found; previous policy data preserved")

    coverage = []
    for country in countries:
        name = country.get("name", "")
        present = norm(name) in found or any(norm(name) in alias or alias in norm(name) for alias in found if len(norm(name)) > 5)
        coverage.append({
            "country": name,
            "status": "manifesto records available" if present else "not covered by this dataset",
            "note": "Coverage status refers only to the Manifesto Project dataset, not to whether this country has political positions or manifestos."
        })

    # Preserve manually researched, source-verified entries. The bulk manifesto
    # importer must never erase curated leader statements, votes or policy records.
    existing_path = ROOT / "data/policies.json"
    try:
        existing = json.loads(existing_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        existing = {}

    output = {
        "updated_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "source": "Manifesto Project Main Dataset",
        "source_url": SOURCE,
        "dataset_version": DATASET,
        "coverage_note": "Comparative party-manifesto coding, not a live feed of politicians' personal statements. Dataset covers a subset of countries and parties; uncovered countries are explicitly marked.",
        "methodology": "Manifesto Project codes quasi-sentences in party election programmes into policy categories. Percentages represent the share of coded manifesto content, not policy support/opposition, implementation, or personal beliefs.",
        "manifesto_emphasis": records,
        "curated_positions": existing.get("curated_positions", []),
        "source_policy": existing.get("source_policy", {}),
        "country_coverage": coverage
    }
    target = ROOT / "data/policies.json"
    target.write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Imported {len(records)} manifesto-party records across {len(found)} source country labels; coverage index contains {len(coverage)} countries.")


if __name__ == "__main__":
    raise SystemExit(main())
