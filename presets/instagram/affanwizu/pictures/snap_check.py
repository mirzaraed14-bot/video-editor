import json,subprocess
J='projects/abw13-seq01-short'; L=json.load(open(J+'/work/pics.json'))
JS=r"""(function(){var R=%s,s=null,i,c,F=4233600000,o={rows:[],bad:[]};
for(i=0;i<app.project.sequences.numSequences;i++) if(app.project.sequences[i].sequenceID==="881b1e3d-ff40-4cc2-8ebd-540d6b405a8b") s=app.project.sequences[i];
if(!s) return "no seq"; var tr=s.videoTracks[1];
for(c=0;c<tr.clips.numItems;c++){var k=tr.clips[c]; for(i=0;i<R.length;i++) if(k.name===R[i][0]&&Number(k.end.ticks)!==R[i][2]*F){var t=new Time(); t.ticks=String(R[i][2]*F); k.end=t;}}
if(tr.clips.numItems!==R.length) o.bad.push("count "+tr.clips.numItems);
for(c=0;c<tr.clips.numItems;c++){k=tr.clips[c]; var r=R[c]; o.rows.push(k.name.slice(0,2)+" "+Number(k.start.ticks)/F+"-"+Number(k.end.ticks)/F);
 if(k.name!==r[0]||Math.abs(Number(k.start.ticks)/F-r[1])>0.001||Math.abs(Number(k.end.ticks)/F-r[2])>0.001) o.bad.push(k.name);
 if(k.projectItem.isOffline()) o.bad.push("offline "+k.name);}
o.v1=s.videoTracks[0].clips.numItems; o.a1=s.audioTracks[0].clips.numItems; o.v3=s.videoTracks[2].clips.numItems; o.endFrames=Number(s.end)/F; return JSON.stringify(o);})()""" % json.dumps([[x['name']+'.png',x['start'],x['end']] for x in L])
o=subprocess.run(['node','lanes/premiere/premiere-bridge.mjs','execute_extendscript',json.dumps({'script':JS})],capture_output=True,text=True,encoding='utf-8',errors='replace').stdout
print(o[o.rfind('\n{\n')+1:][:2500] if '\n{\n' in o else o[-900:])
