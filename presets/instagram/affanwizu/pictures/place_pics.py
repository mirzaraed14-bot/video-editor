# place_pics.py <first> <last>  - lay pics.json[first..last] on V2 of ABW13 / Sequence 01 (by id), read back, never save, never move the playhead
import json,subprocess,sys
J='projects/abw13-seq01-short'; ID='881b1e3d-ff40-4cc2-8ebd-540d6b405a8b'
L=json.load(open(J+'/work/pics.json')); a,b=int(sys.argv[1]),int(sys.argv[2])
R=[dict(p=x['path'],n=x['name'],s=x['start']/60,e=x['end']/60,sc=x['scale'],y=x['cy']/1920) for x in L[a:b+1]]
JS=r"""(function(){
 var R=%s, ID=%s, seq=null, i, out={placed:[]};
 if(app.project.name!=="ABW13.prproj") return JSON.stringify({abort:"project "+app.project.name});
 for(i=0;i<app.project.sequences.numSequences;i++) if(app.project.sequences[i].sequenceID===ID) seq=app.project.sequences[i];
 if(!seq||seq.name!=="Sequence 01") return JSON.stringify({abort:"sequence not found"});
 function sig(tr){var h=[],c;for(c=0;c<tr.clips.numItems;c++){var k=tr.clips[c];h.push(k.start.ticks+":"+k.end.ticks+":"+k.inPoint.ticks);}return h.join("|");}
 function find(bin,p){for(var c=0;c<bin.children.numItems;c++){var k=bin.children[c];if(k.type===2){var f=find(k,p);if(f)return f;}else{try{if(k.getMediaPath().replace(/\\/g,"/").toLowerCase()===p.toLowerCase())return k;}catch(e){}}}return null;}
 var v1=seq.videoTracks[0],a1=seq.audioTracks[0],b4=sig(v1)+"#"+sig(a1),ph=seq.getPlayerPosition().ticks;
 if(v1.clips.numItems!==62||Math.abs(seq.end/254016000000-117.1)>0.01) return JSON.stringify({abort:"V1 changed",n:v1.clips.numItems});
 var tr=seq.videoTracks[1],c;
 for(i=0;i<R.length;i++) for(c=0;c<tr.clips.numItems;c++){var k=tr.clips[c]; if(k.start.seconds<R[i].e-0.001&&k.end.seconds>R[i].s+0.001) return JSON.stringify({abort:"V2 not empty at "+R[i].n});}
 var bin=null; for(i=0;i<app.project.rootItem.children.numItems;i++){var q=app.project.rootItem.children[i]; if(q.type===2&&q.name==="Seq 01 pictures") bin=q;}
 if(!bin) bin=app.project.rootItem.createBin("Seq 01 pictures");
 for(i=0;i<R.length;i++){ var r=R[i], it=find(bin,r.p);
  if(!it){app.project.importFiles([r.p],true,bin,false); it=find(bin,r.p);} if(!it){out.placed.push(r.n+" IMPORT FAILED");continue;}
  it.setInPoint(0,4); it.setOutPoint(r.e-r.s+0.0001,4); tr.overwriteClip(it,r.s+0.0001);
  var cl=null; for(c=0;c<tr.clips.numItems;c++) if(Math.abs(tr.clips[c].start.seconds-r.s)<0.01) cl=tr.clips[c];
  if(!cl){out.placed.push(r.n+" NOT FOUND");continue;}
  if(Math.abs(cl.end.seconds-r.e)>0.0005){var t=new Time(); t.seconds=r.e+0.0001; cl.end=t;}
  var m=null; for(c=0;c<cl.components.numItems;c++) if(cl.components[c].matchName==="AE.ADBE Motion") m=cl.components[c];
  for(c=0;c<m.properties.numItems;c++){var p=m.properties[c]; if(p.displayName==="Position") p.setValue([0.5,r.y],true); if(p.displayName==="Scale") p.setValue(r.sc,true);}
 }
 for(c=0;c<tr.clips.numItems;c++){var k=tr.clips[c],o=[k.name,(k.start.seconds*60).toFixed(2),(k.end.seconds*60).toFixed(2)],m2=null,z;
  for(z=0;z<k.components.numItems;z++) if(k.components[z].matchName==="AE.ADBE Motion") m2=k.components[z];
  for(z=0;z<m2.properties.numItems&&z<5;z++){var pv=m2.properties[z].getValue(); o.push(m2.properties[z].displayName+"="+(pv&&pv.join?pv.join(","):pv));}
  out.placed.push(o.join(" "));}
 out.v1a1Same=(sig(v1)+"#"+sig(a1))===b4; out.playheadSame=seq.getPlayerPosition().ticks===ph; out.active=app.project.activeSequence.name; out.end=seq.end/254016000000;
 return JSON.stringify(out);
})()""" % (json.dumps(R),json.dumps(ID))
r=subprocess.run(['node','lanes/premiere/premiere-bridge.mjs','execute_extendscript',json.dumps({'script':JS})],capture_output=True,text=True,encoding='utf-8',errors='replace')
o=r.stdout; print(o[o.rfind('\n{\n')+1:] if '\n{\n' in o else o[-1500:], r.stderr[-300:])
