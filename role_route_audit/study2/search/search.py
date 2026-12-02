"""Kill-test P7 practice audit 02/12/2026: retrieve published counterfactual-explanation papers on clinical survey/tabular data."""
import json, time, urllib.request, urllib.parse
UA={"User-Agent":"killtest-script"}
def get(url):
    for i in range(4):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(url,headers=UA),timeout=60))
        except Exception as e: print("retry",e); time.sleep(10*(i+1))
    return None
recs={}
def add(src,doi,title,year,abstract=""):
    key=(doi or title or "").lower().replace("https://doi.org/","")
    if not key: return
    r=recs.setdefault(key,{"doi":doi,"title":title,"year":year,"abstract":abstract,"src":set()})
    r["src"].add(src)
    if abstract and not r["abstract"]: r["abstract"]=abstract
Q=['"counterfactual explanation" diabetes','"counterfactual explanations" diabetes','counterfactual BRFSS','counterfactual NHANES','DiCE counterfactual diabetes','"counterfactual" "diabetes health indicators"','"counterfactual explanation" hypertension','"counterfactual explanation" "chronic kidney disease"','"counterfactual explanation" cardiovascular risk','"algorithmic recourse" health','"actionable recourse" clinical','"counterfactual explanations" "clinical decision support"']
# Europe PMC (covers PubMed)
for q in Q:
    d=get("https://www.ebi.ac.uk/europepmc/webservices/rest/search?"+urllib.parse.urlencode({"query":q,"format":"json","pageSize":200,"resultType":"core"}))
    n=0
    for w in (d or {}).get("resultList",{}).get("result",[]):
        add("EPMC",w.get("doi"),w.get("title"),w.get("pubYear"),w.get("abstractText","")); n+=1
    print("EPMC",q,(d or {}).get("hitCount"),n); time.sleep(1)
# OpenAlex
for q in Q:
    d=get("https://api.openalex.org/works?"+urllib.parse.urlencode({"search":q,"per-page":200,"filter":"from_publication_date:2019-01-01","select":"doi,title,publication_year,abstract_inverted_index"}))
    n=0
    for w in (d or {}).get("results",[]):
        ab=""
        if w.get("abstract_inverted_index"):
            pos=[(p,t) for t,ps in w["abstract_inverted_index"].items() for p in ps]; ab=" ".join(t for p,t in sorted(pos))
        add("OA",(w.get("doi") or "").replace("https://doi.org/",""),w.get("title"),w.get("publication_year"),ab); n+=1
    print("OA",q,(d or {}).get("meta",{}).get("count"),n); time.sleep(2)
# Semantic Scholar
for q in Q:
    d=get("https://api.semanticscholar.org/graph/v1/paper/search?"+urllib.parse.urlencode({"query":q.replace('"',''),"limit":100,"fields":"title,year,externalIds,abstract"}))
    n=0
    for w in (d or {}).get("data",[]) or []:
        add("S2",(w.get("externalIds") or {}).get("DOI"),w.get("title"),w.get("year"),w.get("abstract") or ""); n+=1
    print("S2",q,(d or {}).get("total"),n); time.sleep(4)
out=[dict(v,src=sorted(v["src"])) for v in recs.values()]
json.dump(out,open("pool_raw.json","w",encoding="utf-8"),ensure_ascii=False,indent=0)
print("unique",len(out))
