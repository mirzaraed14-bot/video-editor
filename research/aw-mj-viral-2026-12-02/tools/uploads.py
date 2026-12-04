# uploads.py: the AW channel's full uploads list with live view counts (playlistItems + videos, 1 unit each per 50)
import json,subprocess,sys
sys.stdout.reconfigure(encoding="utf-8",errors="replace")
API=["python","-I","research/deep-research-2026-11-14/yt_api.py","aw-mj-viral"]
def call(a):
    r=subprocess.run(API+a,capture_output=True,text=True,encoding="utf-8"); sys.stderr.write(r.stderr[-300:]); return json.loads(r.stdout)
v=call(["videos","part=snippet","id=xuRARsLf-u4"]); ch=v["items"][0]["snippet"]["channelId"]; pl="UU"+ch[2:]
ids=[];tok=None
while True:
    a=["playlistItems","part=contentDetails","maxResults=50","playlistId="+pl]+(["pageToken="+tok] if tok else [])
    d=call(a); ids+=[i["contentDetails"]["videoId"] for i in d["items"]]; tok=d.get("nextPageToken")
    if not tok: break
rows=[]
for i in range(0,len(ids),50):
    d=call(["videos","part=snippet,statistics,contentDetails","id="+",".join(ids[i:i+50])])
    for it in d["items"]:
        rows.append(dict(id=it["id"],date=it["snippet"]["publishedAt"][:10],views=int(it["statistics"].get("viewCount",0)),likes=it["statistics"].get("likeCount"),dur=it["contentDetails"]["duration"],title=it["snippet"]["title"]))
json.dump(rows,open("research/aw-mj-viral-2026-12-02/api/uploads.json","w",encoding="utf-8"),ensure_ascii=False)
print(len(rows),"uploads")
