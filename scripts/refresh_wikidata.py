#!/usr/bin/env python3
"""Weekly discovery index for heads of state and government from Wikidata.
Wikidata is not an authoritative source; every result requires verification."""
import json, urllib.parse, urllib.request, datetime, pathlib, sys
ENDPOINT = "https://query.wikidata.org/sparql"
QUERY = """
SELECT ?country ?countryLabel ?person ?personLabel ?position ?positionLabel WHERE {
  ?country wdt:P31/wdt:P279* wd:Q3624078;
           wdt:P297 ?iso2.
  FILTER NOT EXISTS { ?country wdt:P576 ?dissolved. }
  {
    ?country p:P6 ?officeStatement.
    ?officeStatement ps:P6 ?person.
    FILTER NOT EXISTS { ?officeStatement pq:P582 ?officeEnd. }
    BIND(wd:Q2285706 AS ?position)
  } UNION {
    ?country p:P35 ?officeStatement.
    ?officeStatement ps:P35 ?person.
    FILTER NOT EXISTS { ?officeStatement pq:P582 ?officeEnd. }
    BIND(wd:Q48352 AS ?position)
  }
  ?person wdt:P31 wd:Q5.
  FILTER NOT EXISTS { ?person wdt:P570 ?death. }
  SERVICE wikibase:label { bd:serviceParam wikibase:language "en". }
}
LIMIT 600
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
        item={"name":val("personLabel"),"position":val("positionLabel"),"country":val("countryLabel"),"role_type":"head_of_government" if val("position")=="http://www.wikidata.org/entity/Q2285706" else "head_of_state","source":person,"source_name":"Wikidata (discovery only)"}
        records[(val("country"),person,val("positionLabel"))]=item
    output={"updated_at":datetime.datetime.now(datetime.timezone.utc).isoformat(),"source":"Wikidata Query Service","methodology":"Automated discovery of current heads of state (P35) and heads of government (P6) for extant ISO-coded sovereign states. Historical/dissolved country entities and deceased people are excluded. Wikidata is discovery only; verify every officeholder against an official government source before publication.","leaders":list(records.values())}
    path=pathlib.Path("data/leaders.json"); path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(output,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print("Wrote",len(records),"officeholder records")
if __name__=="__main__": main()
