import sys; from jogom import *
PREP="""()=>{window.go=(n,dt=.016)=>{for(let i=0;i<n;i++){J.passoJogo(dt);for(const k in J.I.p)J.I.p[k]=false}};J.comeca(false);J.pulaCena();go(2);J.P.etapa=1;J.G.semVirar=false;J.G.horaFixa=10;J.P.hp=J.P.hpM=300;document.querySelectorAll('#mare,#hud,#bts').forEach(e=>e.style.display='none')}"""
def prep(g): g.evaluate(PREP)
def entra(g,id):
    r=g.evaluate("async id=>{const p=J.PORTAS.find(p=>p.id===id);J.poePlayer(p.x+Math.sin(p.ry)*2.5,p.y,p.z+Math.cos(p.ry)*2.5,p.ry+Math.PI);const t=setInterval(()=>J.passoJogo(.016),16);const r=await J.entraEm(id,p);clearInterval(t);return [r,!!J.DENTRO]}",id); return r
def poe(g,x,y,z,yaw,s=1,n=30): g.evaluate("([x,y,z,w,s,n])=>{J.poePlayer(x,y,z,w,s);J.P.hp=J.P.hpM;go(n)}",[x,y,z,yaw,s,n])
if __name__=='__main__':
    with abre(960,540,2) as g:
        prep(g); 
        import time; t=time.time(); print(entra(g,'vig'),round(time.time()-t,1))
        L=[('ent',0,6.02,41,3.14),('ref',0,6.02,28,3.14),('refs',0,14,26,3.14,-1),('poc',0,10.22,8.6,3.14),('cor',-16,10.22,-1,-1.57),('bom',-41,10.22,-1,-1.57),('pai',16,.02,0,1.57),('ars',35,.02,0,1.57),('gal',0,15.02,-18.4,3.14),('cap',0,14.22,-49.4,3.14),('are',0,14.22,-64.5,3.14),('are2',0,8.02,-76,3.14)]
        for n,x,y,z,w,*s in L:
            if n=='pai' or n=='ars': g.evaluate("()=>{J.DENTRO.st.mare=1;J.DENTRO.m=1}")
            else: g.evaluate("()=>{J.DENTRO.st.mare=0;J.DENTRO.m=0;if(J.DENTRO.boss){J.pulaCena()}}")
            poe(g,x,y,z,w,*(s or [1])); foto(g,'v_'+n)
        print(g.evaluate("[J.renderer.info.render.calls,J.renderer.info.render.triangles]"))
