import hashlib, json
DATASETS=[{"name":"sensor_readings","rows":[{"device_id":1,"temp":28.1,"ts":"2026-12-30"},
{"device_id":2,"temp":27.9,"ts":"2026-12-30"}]},
{"name":"devices","rows":[{"device_id":1,"room":"lab"},{"device_id":2,"room":"roof"}]},
{"name":"users","rows":[{"user_id":7,"name":"Prat"}]}]
def infer_type(values):
    vals=[v for v in values if v is not None]
    if vals and all(isinstance(v,int) for v in vals): return "int"
    if vals and all(isinstance(v,(int,float)) for v in vals): return "float"
    return "str"
def schema_of(ds):
    if not ds["rows"]: raise ValueError("dataset has no rows")
    cols={}
    for col in ds["rows"][0]:
        cols[col]=infer_type([r.get(col) for r in ds["rows"]])
    return cols
def fingerprint(ds):
    return hashlib.sha256(json.dumps(schema_of(ds),sort_keys=True).encode()).hexdigest()[:10]
def catalog(datasets=DATASETS):
    return [{"name":d["name"],"rows":len(d["rows"]),"schema":schema_of(d),
             "fingerprint":fingerprint(d)} for d in datasets]
def search_catalog(query,datasets=DATASETS):
    q=query.lower()
    return [c["name"] for c in catalog(datasets)
            if q in c["name"] or any(q in col for col in c["schema"])]
def join_candidates(datasets=DATASETS):
    out=[]
    cats=catalog(datasets)
    for i,a in enumerate(cats):
        for b in cats[i+1:]:
            shared=[c for c in a["schema"] if c in b["schema"] and a["schema"][c]==b["schema"][c]]
            for col in shared:
                out.append({"left":a["name"],"right":b["name"],"on":col})
    return out
def run_demo():
    return json.dumps({"catalog":catalog(),"search_temp":search_catalog("temp"),
      "joins":join_candidates(),"audit":["fingerprint = hash of schema only, not data"]},indent=2)
