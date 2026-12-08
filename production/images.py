import json, urllib.request, urllib.parse, pathlib, sys
def main():
    topic=" ".join(sys.argv[1:]).strip()
    params={"action":"query","generator":"search","gsrsearch":topic,"gsrnamespace":6,"gsrlimit":15,"prop":"imageinfo","iiprop":"url|extmetadata|mime","format":"json"}
    req=urllib.request.Request("https://commons.wikimedia.org/w/api.php?"+urllib.parse.urlencode(params),headers={"User-Agent":"ThePastVerified/0.1 (historical image discovery)"})
    with urllib.request.urlopen(req,timeout=45) as r: data=json.load(r)
    results=[]
    for page in data.get("query",{}).get("pages",{}).values():
        info=page.get("imageinfo",[{}])[0]; meta=info.get("extmetadata",{})
        val=lambda key:meta.get(key,{}).get("value","")
        license=val("LicenseShortName")
        if license not in {"Public domain","CC0","CC BY 4.0","CC BY 3.0","CC BY-SA 4.0","CC BY-SA 3.0"}: continue
        if info.get("mime") not in {"image/jpeg","image/png"}: continue
        results.append({"title":page["title"],"url":info.get("url"),"description_url":info.get("descriptionurl"),"license":license,"license_url":val("LicenseUrl"),"artist":val("Artist"),"review_required":True})
    out=pathlib.Path("output");out.mkdir(exist_ok=True)
    (out/"images.json").write_text(json.dumps(results,ensure_ascii=False,indent=2))
if __name__=="__main__": main()
