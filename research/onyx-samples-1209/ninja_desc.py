import json,sys,os,re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from yt_get import get
sys.stdout.reconfigure(encoding="utf-8")
ids=["gCcErJLET0E","6gtLSwMyQ3c","_zxN45ED9gE","2mdKluiJpcc","fwPjvNUUtiI","_h5trdbjsSg"]
for v in get("videos",part="snippet",id=",".join(ids))["items"]:
    d=v["snippet"]["description"]; t=v["snippet"]["title"]
    lines=[l for l in d.split("\n") if re.match(r"^\(?\d{1,2}:\d{2}",l.strip()) and re.search(r"(?i)\bai\b|robot|openai|bot|artificial|machine|chatgpt",l)]
    head=d.split("THANKS TO")[0][:500].replace("\n"," ")
    print("=====",v["id"],v["snippet"]["publishedAt"][:10],t[:90]); print(head); print("AI chapters:",lines[:10])
