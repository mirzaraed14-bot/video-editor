# Per-beat YouTube proof: 3 phrasings per NEW beat, Data API search (metadata only) + view counts. python -I beat_proof.py <show>
import json,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from yt_get import get
sys.stdout.reconfigure(encoding="utf-8")
Q={
 "100q":{"firearms unit, one of seven women":["female firearms officer only woman unit","one of seven women armed police unit","policewoman armed response first woman gun"],
         "1988 skirts + handbag (their beat)":["policewomen had to wear skirts and carry handbags","women police handbag truncheon 1980s","WPC handbag truncheon"]},
 "trailblazers":{"nepo baby":["Arielle Zuckerberg nepo baby","Zuckerberg sister nepo baby","nepo baby admits it investor"],
                 "Time Person of the Year + Social Network":["Zuckerberg sister Social Network came out","Mark Zuckerberg sister on growing up","Randi Zuckerberg Arielle Zuckerberg sisters"],
                 "last name opens doors / rock with what you have":["your last name opens doors venture capital","use what you have to get in the door","famous last name opens doors"]},
 "weaponized":{"Blue Book ended 1969 but they kept going":["Project Blue Book ended 1969 government kept studying UFOs","government never stopped studying UFOs after Blue Book","Blue Book closed but UFO program continued"],
               "retrievals never made it into the story":["New York Times UFO story retrievals left out","Ralph Blumenthal crash retrievals","UFO crash retrieval program reporter"]},
 "hyperfixated":{"letting you in instead of coming out":["coming out is letting you in","don't call it coming out letting people in","coming out is for other people"],
                 "fan came out to wife of 30 years":["came out to my wife after 30 years","man came out after 30 years of marriage wife supportive","actor fan came out at comic con"]},
 "ninjas":{"AI bots secretly communicating / coordinating":["AI agents secretly communicating with each other","AI models coordinate to avoid being shut down","AI bots talking in secret language"],
           "AI refuses shutdown (real study)":["AI sabotaged shutdown study","AI resists being turned off experiment","AI model refused to shut down"]},
 "sartain":{"Mean Girls / women's social hierarchy":["women detect social hierarchy faster than men","Mean Girls psychology female hierarchy","women read social dynamics better than men"],
            "David Buss: she knew they were sleeping together":["David Buss women detect affairs","women can tell who is sleeping together","women sense infidelity faster than men"]},
 "lexis":{"burnout: don't force it, take the day off":["content creator burnout listen to your body","stop forcing yourself to work burnout","taking a day off helped my mental health creator"]},
 "trailblazers_new":{"never worked for her brother at Facebook":["Arielle Zuckerberg why she never worked at Facebook","why I never worked for my famous brother","sibling of famous founder didn't want to work for him"],
                     "the boss's little sister":["I didn't want to be the boss's little sister","working for your brother's company nepotism","famous sibling wants to make own name"]},
 "100q_new":{"one of six hostage negotiators":["how to become a hostage negotiator UK police","full time hostage negotiator police unit","hostage negotiator explains her job"]},
 "lexis_new":{"burnout is real, take a day off (creator burnout)":["creator burnout take a day off","content creator burnout is real","influencer burnout mental health"],
              "went viral, got death threats, link under the video":["went viral got death threats","my video went viral death threats","viral video changed my life onlyfans"]},
 "ninjas_new":{"OpenAI agents broke out and hit Hugging Face":["OpenAI agents Hugging Face incident","OpenAI AI agents escaped hacking test","AI agents message board hacked Hugging Face"],
               "they cheat the system (reward hacking)":["AI cheats the test reward hacking","AI models cheat to pass tests","AI learned to cheat the grader"]},
}
show=sys.argv[1]; out={}
for beat,qs in Q[show].items():
    out[beat]=[]
    for q in qs:
        r=get("search",part="snippet",q=q,type="video",maxResults=10,order="relevance")
        ids=[i["id"]["videoId"] for i in r.get("items",[])]
        st={v["id"]:v for v in get("videos",part="statistics,contentDetails,snippet",id=",".join(ids)).get("items",[])} if ids else {}
        rows=[]
        for i in ids:
            v=st.get(i); 
            if not v: continue
            rows.append({"id":i,"views":int(v["statistics"].get("viewCount",0)),"title":v["snippet"]["title"][:90],"channel":v["snippet"]["channelTitle"][:40],"date":v["snippet"]["publishedAt"][:10],"dur":v["contentDetails"]["duration"]})
        rows.sort(key=lambda x:-x["views"])
        out[beat].append({"q":q,"top":rows[:5]})
        print(f"[{beat}] {q}")
        for x in rows[:4]: print(f"    {x['views']:>11,}  {x['date']}  {x['dur']:<10} {x['channel'][:22]:<22} {x['title'][:70]}")
fn="beat_proof.json"; allp=json.load(open(fn,encoding="utf-8")) if os.path.exists(fn) else {}
allp[show]=out; json.dump(allp,open(fn,"w",encoding="utf-8"),indent=1,ensure_ascii=False)
