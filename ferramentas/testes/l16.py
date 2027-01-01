from camp import *
with abre(480,270,0) as g:
    er=[]; g.on('pageerror',lambda e:er.append(str(e)[:400])); ev=g.evaluate; prep(g); ev("()=>{J.P.etapa=1;J.I.fonte='controle'}"); entra(g,'q_bol')
    print(ev("()=>{const b=J.DENTRO.coisas.find(c=>c.id==='tb');J.poePlayer(0,J.PRY+.02,J.PRZ,3.14);go(20);const L=[];for(const q of [[-1,5.1],[0,1.05],[-1,-.75],[1.5,-5.15]]){b.p=[...q];b.v=[0,0];if(q[1]<2)b.cp=Math.max(b.cp||0,q[1]<-3.6?3:q[1]<-.6?2:1);go(3);const c=b.cai;go(100);L.push([!!c,b.p.map(v=>+v.toFixed(1)),!b.cai])}b.volta(1);L.push(b.p);return L}"),ev("J.DENTRO.coisas.filter(c=>c.constructor===J.COISAS.brinquedo).map(c=>c.g.visible)"),er)
