import json,subprocess
J='projects/abw13-seq01-short'; O=json.load(open(J+'/work/pics-v1.json')); N=json.load(open(J+'/work/pics.json'))
old=[[x['name']+'.png',x['start'],x['end'],x['scale'],x['cy']/1920] for x in O]; drop=[o['name']+'.png' for o,n in zip(O,N) if o['name']!=n['name']]; g=N[4]
JS=r"""(function(){var R=%s,D=%s,s=null,i,c,z,F=4233600000,o={removed:[]};
for(i=0;i<app.project.sequences.numSequences;i++) if(app.project.sequences[i].sequenceID==="881b1e3d-ff40-4cc2-8ebd-540d6b405a8b") s=app.project.sequences[i];
if(!s) return JSON.stringify({abort:"no seq"}); var tr=s.videoTracks[1]; function mo(k){for(var q=0;q<k.components.numItems;q++) if(k.components[q].matchName==="AE.ADBE Motion") return k.components[q];}
function pr(k,n){var m=mo(k);for(var q=0;q<m.properties.numItems;q++) if(m.properties[q].displayName===n) return m.properties[q];}
if(s.videoTracks[0].clips.numItems!==62||s.audioTracks[0].clips.numItems!==62||tr.clips.numItems!==R.length||Number(s.end)/F!==7026) return JSON.stringify({abort:"timeline changed",v2:tr.clips.numItems});
for(c=0;c<R.length;c++){var k=tr.clips[c],r=R[c],p=pr(k,"Position").getValue(); if(k.name!==r[0]||Number(k.start.ticks)/F!==r[1]||Number(k.end.ticks)/F!==r[2]||Math.abs(pr(k,"Scale").getValue()-r[3])>0.01||Math.abs(p[1]-r[4])>0.0005||Math.abs(p[0]-0.5)>0.0005) return JSON.stringify({abort:"he touched "+k.name});}
for(c=tr.clips.numItems-1;c>=0;c--){k=tr.clips[c]; for(z=0;z<D.length;z++) if(k.name===D[z]){o.removed.push(k.name); k.remove(false,false); break;}}
for(c=0;c<tr.clips.numItems;c++) if(tr.clips[c].name===%s){pr(tr.clips[c],"Scale").setValue(%s,true); pr(tr.clips[c],"Position").setValue([0.5,%s],true);}
o.v2=tr.clips.numItems; return JSON.stringify(o);})()"""%(json.dumps(old),json.dumps(drop),json.dumps(g['name']+'.png'),g['scale'],g['cy']/1920)
o=subprocess.run(['node','lanes/premiere/premiere-bridge.mjs','execute_extendscript',json.dumps({'script':JS})],capture_output=True,text=True,encoding='utf-8',errors='replace').stdout
print(o[o.rfind('\n{\n')+1:][:900] if '\n{\n' in o else o[-700:])
