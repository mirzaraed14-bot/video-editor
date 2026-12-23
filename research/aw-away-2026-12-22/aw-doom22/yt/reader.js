// muted transcript reader used in the built-in browser; RX = lines to keep
clearInterval(window.__m); window.__m=setInterval(()=>document.querySelectorAll('video,audio').forEach(m=>{m.muted=true;m.pause()}),150);
