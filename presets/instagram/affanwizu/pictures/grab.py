import json,subprocess,os,sys
out=os.path.abspath('projects/abw13-seq01-short/work/grabs').replace('/','\\')
JS=r"""(function(){app.enableQE(); var s=app.project.activeSequence; if(!s||s.sequenceID!=="881b1e3d-ff40-4cc2-8ebd-540d6b405a8b") return "not active";
var q=qe.project.getActiveSequence(),r=[],F=%s,i,ph=s.getPlayerPosition().ticks; for(i=0;i<F.length;i++){var f=F[i],m=Math.floor(f/3600),x=Math.floor(f/60)%%60,g=f%%60; function z(n){return (n<10?"0":"")+n;}
 try{q.exportFramePNG("00:"+z(m)+":"+z(x)+":"+z(g),%s+"\\f"+f); r.push(f+" ok");}catch(e){r.push(f+" "+e);}} r.push("playhead same "+(s.getPlayerPosition().ticks===ph)); return JSON.stringify(r);})()"""%(json.dumps([int(a) for a in sys.argv[1:]]),json.dumps(out))
o=subprocess.run(['node','lanes/premiere/premiere-bridge.mjs','execute_extendscript',json.dumps({'script':JS})],capture_output=True,text=True,encoding='utf-8',errors='replace').stdout; print(o[-400:])
