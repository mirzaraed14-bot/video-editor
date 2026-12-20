import json,sys
sys.stdout.reconfigure(encoding='utf-8')
s=open(sys.argv[1],encoding='utf-8').read(); s=s[s.index('{'):]
d,end=json.JSONDecoder().raw_decode(s)
for i in d.get('items',[]):
    vid=i['id'] if isinstance(i['id'],str) else i['id'].get('videoId')
    sn=i.get('snippet',{}); st=i.get('statistics',{}); cd=i.get('contentDetails',{})
    print(vid, sn.get('channelTitle'),'|',sn.get('title'),'|',sn.get('publishedAt','')[:10],'|',st.get('viewCount',''),st.get('likeCount',''),'|',cd.get('duration',''),cd.get('definition',''))
