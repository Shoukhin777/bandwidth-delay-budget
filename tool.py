# Created and owned by Shoukhin.
"""Exact integer bandwidth-delay and window-budget model."""
import argparse
import json

def integer(x,minimum=0,maximum=10**18):
    if type(x) is not int or not minimum<=x<=maximum:raise ValueError("invalid integer")
    return x

def analyze(data):
    if not isinstance(data,dict):raise ValueError("object required")
    multiplier=integer(data.get("buffer_multiplier",1),1,1024)
    paths=data.get("paths")
    if not isinstance(paths,list) or len(paths)>10000:raise ValueError("invalid paths")
    rows=[];seen=set()
    for path in paths:
        if not isinstance(path,dict):raise ValueError("invalid path")
        name=path.get("id")
        if not isinstance(name,str) or not name.strip() or name in seen:raise ValueError("invalid ID")
        seen.add(name)
        rate=integer(path.get("rate_bps"));rtt=integer(path.get("rtt_us"),1)
        window=integer(path.get("window_bytes"))
        bdp=(rate*rtt+7999999)//8000000
        window_rate=window*8000000//rtt
        usable=min(rate,window_rate)
        rows.append({"id":name,"rate_bps":rate,"rtt_us":rtt,"window_bytes":window,
                     "bdp_bytes":bdp,"window_shortfall_bytes":max(0,bdp-window),
                     "modeled_rate_bps":usable,"buffer_budget_bytes":bdp*multiplier})
    rows.sort(key=lambda x:x["id"])
    return {"paths":rows,"total_capacity_bps":sum(x["rate_bps"] for x in rows),
            "total_modeled_rate_bps":sum(x["modeled_rate_bps"] for x in rows),
            "total_buffer_budget_bytes":sum(x["buffer_budget_bytes"] for x in rows)}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("file");a=p.parse_args()
    try:
        with open(a.file,encoding="utf-8") as f:data=json.load(f)
        print(json.dumps(analyze(data),indent=2))
    except (OSError,ValueError):p.error("invalid path budget")
if __name__=="__main__":main()
