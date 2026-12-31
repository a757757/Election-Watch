#!/usr/bin/env python3
"""Weekly, source-attributed officeholder index from Wikidata.
This is an index, not an authoritative legal or election database."""
import json, urllib.parse, urllib.request, datetime, pathlib, sys
ENDPOINT = "https://query.wikidata.org/sparql"
QUERY = """
SELECT ?countryLabel ?personLabel ?positionLabel ?person ?country WHERE {
  ?country wdt:P31/wdt:P279* wd:Q3624078.
  ?person p:P39 ?statement.
  ?statement ps:P39 ?position.
  VALUES ?position { wd:Q48352 wd:Q30185 wd:Q30461 wd:Q191954 wd:Q83307 wd:Q2285706 wd:Q15980158 wd:Q14212 wd:Q13218630 wd:Q18907842 }
  ?statement pq:P768 ?country.
  SERVICE wikibase:label { bd:serviceParam wikibase:language "en". }
}
LIMIT 2500
"""
def main():
    url=ENDPOINT+"?query="+urllib.parse.quote(QUERY)+"&format=json"
    req=urllib.request.Request(url,headers={"User-Agent":"ElectionWatch/1.0 (public-interest research; weekly index)","Accept":"application/sparql-results+json"})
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
        records[person]=item
    output={"updated_at":datetime.datetime.now(datetime.timezone.utc).isoformat(),"source":"Wikidata Query Service","methodology":"Structured public-office statements; coverage and position matching are incomplete and require verification.","leaders":list(records.values())}
    path=pathlib.Path("data/leaders.json"); path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(output,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print("Wrote",len(records),"officeholder records")
if __name__=="__main__": main()
