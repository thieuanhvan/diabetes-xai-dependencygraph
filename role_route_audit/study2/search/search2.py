"""Kill-test P7 round 2 (02/12/2026): S2 bulk, wider disease scope, forward citations of DiCE and Lenatti 2022."""
import json, time, urllib.request, urllib.parse
UA={"User-Agent":"killtest-script"}
def get(url,backoff=(10,20,40,80)):
    for b in (0,)+backoff:
        if b: time.sleep(b)
        try: return json.load(urllib.request.urlopen(urllib.request.Request(url,headers=UA),timeout=90))
        except Exception as e: print("retry",str(e)[:60],flush=True)
    return None
recs={}
def add(src,doi,title,year,abstract=""):
    doi=(doi or "").replace("https://doi.org/","").lower()
    key=doi or (title or "").lower()
    if not key: return
    r=recs.setdefault(key,{"doi":doi,"title":title,"year":year,"abstract":abstract or "","src":set()})
    r["src"].add(src)
    if abstract and not r["abstract"]: r["abstract"]=abstract
def inv(ii):
    if not ii: return ""
    pos=[(p,t) for t,ps in ii.items() for p in ps]; return " ".join(t for p,t in sorted(pos))
# 1) Semantic Scholar bulk
S2Q=['counterfactual explanation + (patient | clinical | medical | disease | health)',
     'counterfactual explanations + (diabetes | cardiovascular | heart | kidney | hypertension | stroke | cancer | sepsis | ICU)',
     'DiCE + counterfactual + (patient | clinical | disease)',
     '(algorithmic recourse | actionable recourse) + (patient | clinical | health)']
for q in S2Q:
    tok=None; n=0
    while True:
        u="https://api.semanticscholar.org/graph/v1/paper/search/bulk?"+urllib.parse.urlencode({"query":q,"fields":"title,year,externalIds,abstract","year":"2019-"}|({"token":tok} if tok else {}))
        d=get(u)
        if not d: break
        for w in d.get("data",[]) or []:
            add("S2bulk",(w.get("externalIds") or {}).get("DOI"),w.get("title"),w.get("year"),w.get("abstract")); n+=1
        tok=d.get("token"); time.sleep(3)
        if not tok or n>=3000: break
    print("S2bulk",q,n,flush=True)
# 2) wider OpenAlex / Europe PMC queries
W=['"counterfactual explanations" patients','"counterfactual explanation" "machine learning" clinical','"counterfactual explanations" cancer','"counterfactual explanations" sepsis','"counterfactual explanations" "intensive care"','"counterfactual explanations" stroke','"counterfactual explanations" "electronic health records"','"what-if" "machine learning" "risk prediction" counterfactual','"minimal changes" counterfactual prediction patients']
for q in W:
    d=get("https://www.ebi.ac.uk/europepmc/webservices/rest/search?"+urllib.parse.urlencode({"query":q,"format":"json","pageSize":500,"resultType":"core"}))
    for w in (d or {}).get("resultList",{}).get("result",[]): add("EPMC2",w.get("doi"),w.get("title"),w.get("pubYear"),w.get("abstractText",""))
    time.sleep(1)
    d=get("https://api.openalex.org/works?"+urllib.parse.urlencode({"search":q,"per-page":200,"filter":"from_publication_date:2019-01-01","select":"doi,title,publication_year,abstract_inverted_index"}))
    for w in (d or {}).get("results",[]): add("OA2",w.get("doi"),w.get("title"),w.get("publication_year"),inv(w.get("abstract_inverted_index")))
    print("wide",q,flush=True); time.sleep(2)
# 3) forward citations (OpenAlex cites:) filtered to medical terms
for doi in ["10.1145/3351095.3372850", "WITHHELD_SEED_DOI", "10.1145/3287560.3287566"]:  # the second seed is a coded record; its DOI is given to the editor and reviewers
    w=get("https://api.openalex.org/works/doi:"+doi)
    if not w: continue
    wid=w["id"].split("/")[-1]; cur="*"; n=0
    while cur:
        d=get("https://api.openalex.org/works?"+urllib.parse.urlencode({"filter":f"cites:{wid}","search":"patient OR clinical OR medical OR disease OR health","per-page":200,"cursor":cur,"select":"doi,title,publication_year,abstract_inverted_index"}))
        if not d: break
        for x in d["results"]: add("cites:"+doi,x.get("doi"),x.get("title"),x.get("publication_year"),inv(x.get("abstract_inverted_index"))); n+=1
        cur=d["meta"].get("next_cursor"); time.sleep(2)
        if not d["results"]: break
    print("cites",doi,n,flush=True)
out=[dict(v,src=sorted(v["src"])) for v in recs.values()]
json.dump(out,open("pool2_raw.json","w",encoding="utf-8"),ensure_ascii=False,indent=0)
print("unique",len(out),flush=True)
