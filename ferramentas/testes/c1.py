import sys; from r1 import *
import time
def errs(g): return g.evaluate("()=>window.ERR||[]")
if __name__=='__main__':
    q=sys.argv[1] if len(sys.argv)>1 else 'tudo'
    with abre(960,540,2) as g:
        prep(g); E=[]; g.on('pageerror',lambda e:E.append(str(e)[:300])); g.on('console',lambda m:m.type=='error' and E.append(m.text[:300]))
        if q in('tudo','pul'):
            print(entra(g,'pul'),E[:4]); g.evaluate("()=>{J.poeItem('veu',1,1);J.P.hpM=900}")
            for n,x,y,z,w in [('gar',0,.02,36,3.14),('bro',0,.02,18,3.14),('bro2',0,4.02,-6,0),('alv',-17,.02,17,-2.4),('cav',-34.5,7.02,-4.6,3.0),('cav2',-24,.02,-26,.3),('vel',17,.02,16,2.0),('nov',39.5,.02,-6.4,3.14),('nic',29,-6.98,-6,3.14),('ant',0,4.02,-10,3.14),('are',0,4.02,-22.5,3.14)]:
                poe(g,x,y,z,w); foto(g,'p_'+n); print(n,g.evaluate("[J.DENTRO.sala&&J.DENTRO.sala.id,+J.P.pos.y.toFixed(2),J.renderer.info.render.calls,J.renderer.info.render.triangles]"),E[-1:])
        if q in('tudo','nin','est'):
            pass
        print(E[:8])
