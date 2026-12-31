#!/usr/bin/env python3
"""Weekly discovery index for heads of state and government from Wikidata.
Wikidata is not an authoritative source; every result requires verification."""
import json, urllib.parse, urllib.request, datetime, pathlib, sys
ENDPOINT = "https://query.wikidata.org/sparql"
QUERY = """
SELECT ?country ?countryLabel ?person ?personLabel ?positionLabel WHERE {
  ?country wdt:P31/wdt:P279* wd:Q3624078.
  {
    ?country wdt:P6 ?person.
    BIND(wd:Q30185 AS ?position)
  } UNION {
    ?country wdt:P35 ?person.
    BIND(wd:Q48352 AS ?position)
  }
  SERVICE wikibase:label { bd:serviceParam wikibase:language "en". }
}
LIMIT 1200
"""
def main():
    url=ENDPOINT+"?query="+urllib.parse.quote(QUERY)+"&format=json"
    req=urllib.request.Request(url,headers={"User-Agent":"ElectionWatch/1.1 (weekly public officeholder index)","Accept":"application/sparql-results+json"})
    try:
        with urllib.request.urlopen(req,timeout=75) as response: data=json.load(response)
    except Exception as exc:
        print("Wikidata refresh unavailable; preserving previous data:",exc); sys.exit(0)
    records={}
    for row in data.get("results",{}).get("bindings",[]):
        def val(k): return row.get(k,{}).get("value","")
        person=val("person")
        if not person: continue
        item={"name":val("personLabel"),"position":val("positionLabel"),"country":val("countryLabel"),"source":person}
        records[(val("country"),person,val("positionLabel"))]=item
    output={"updated_at":datetime.datetime.now(datetime.timezone.utc).isoformat(),"source":"Wikidata Query Service","methodology":"Automated discovery of Wikidata head-of-state and head-of-government properties. Data may be missing or stale; verify against official government sources.","leaders":list(records.values())}
    path=pathlib.Path("data/leaders.json"); path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(output,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print("Wrote",len(records),"officeholder records")
if __name__=="__main__": main()
