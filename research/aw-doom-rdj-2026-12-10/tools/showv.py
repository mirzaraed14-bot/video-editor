# showv.py <videos.json> : id, title, channel, date, length, stats, description head. showv.py -c <comments.json> [n] : likes + text.
import json,sys
sys.stdout.reconfigure(encoding='utf-8',errors='replace')
if sys.argv[1]=='-c':
    d=json.load(open(sys.argv[2],encoding='utf-8'))
    for i in d.get('items',[])[:int(sys.argv[3]) if len(sys.argv)>3 else 20]:
        c=i['snippet']['topLevelComment']['snippet'];print(c['likeCount'],c['textDisplay'][:300])
else:
    for i in json.load(open(sys.argv[1],encoding='utf-8'))['items']: print(i['id'],'|',i['snippet']['title'],'|',i['snippet']['channelTitle'],i['snippet']['publishedAt'],i['contentDetails']['duration'],i['contentDetails']['definition'],i['statistics'],'\n',i['snippet']['description'][:300])
