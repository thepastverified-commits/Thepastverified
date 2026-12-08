import json, urllib.request, urllib.parse, sys, pathlib

def get(url, params):
    req=urllib.request.Request(url+"?"+urllib.parse.urlencode(params),headers={"User-Agent":"ThePastVerified/0.1 (academic metadata discovery)"})
    with urllib.request.urlopen(req,timeout=45) as response:
        return json.load(response)

def main():
    topic=" ".join(sys.argv[1:]).strip()
    if not topic: raise SystemExit("Supply a historical research topic")
    data=get("https://api.crossref.org/works",{"query.bibliographic":topic,"rows":15,"filter":"type:journal-article"})
    sources=[]
    for item in data["message"]["items"]:
        sources.append({"title":item.get("title",[""])[0],"doi":item.get("DOI"),"url":item.get("URL"),"publisher":item.get("publisher"),"authors":[a.get("family","") for a in item.get("author",[])],"abstract":item.get("abstract"),"verification":"metadata only; full text and claims require editorial verification"})
    out=pathlib.Path("output");out.mkdir(exist_ok=True)
    (out/"research.json").write_text(json.dumps({"topic":topic,"sources":sources,"approved":False},ensure_ascii=False,indent=2))

if __name__=="__main__": main()
