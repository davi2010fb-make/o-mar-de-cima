import cv2,numpy as np,subprocess,sys,os
from PIL import Image,ImageDraw,ImageFont
W,H,PH,FPS=1280,720,536,24; Y0=(H-PH)//2; rng=np.random.default_rng(3)
# corte: início (s), plano, quadro inicial, entrada
T=[(0,'ceu',0,'preto'),(5,'vila',0,'funde'),(10,'corrente',0,'funde'),(13.75,'iuna',0,'funde'),(17.5,'vira',0,'flash'),(20,'corre',0,'chicote'),(22.5,'sobe',0,'chicote'),(25,'rio',0,'agua'),(27.5,'feira',0,'chicote'),(30,'luta1',0,'soco'),(31.25,'luta2',0,'soco'),(32.5,'bosque',0,'chicote'),(33.75,'vortice',0,'chicote'),(35,'rei',0,'soco'),(36.25,'sombrio',0,'soco'),(37.5,'casco',0,'flash'),(40,'moreia',0,'soco'),(41.25,'engasgo',0,'soco'),(42.5,'cidade',0,'soco'),(43.75,'cepa',0,'soco'),(45,'mare',0,'flash'),(47.5,'mluta',0,'soco'),(48.75,'luta3',0,'soco'),(49.375,'olho',0,'soco'),(50,'casco2',0,'soco'),(50.625,'mluta2',0,'soco'),(51.25,'quebra',0,'flash'),(52.5,None,0,'')]
TX=[(2.5,4.7,'O mar virou céu'),(6.875,9.3,'Há quinze anos'),(11.25,13.4,'Três correntes o seguram'),(15,17.3,'Alguém canta lá dentro'),(18.75,19.9,'Vire a gravidade'),(23.125,24.7,'Suba até o mar'),(25.625,27.35,'Nade pelo céu'),(38.125,39.85,'O fundo acordou'),(45.625,47.35,'Quem segura o mar?')]
def texto(s,px,tr):
    f=ImageFont.truetype('forum.ttf',px*2); x=0; L=[]
    for ch in s: L.append(x); x+=f.getlength(ch)+tr*2
    im=Image.new('L',(int(x)+80,px*4),0); d=ImageDraw.Draw(im); [d.text((40+a,px),ch,font=f,fill=255) for a,ch in zip(L,s)]
    return np.asarray(im.resize((im.width//2,im.height//2),Image.LANCZOS)).astype(np.float32)/255
MT={s:texto(s,58,3) for _,_,s in TX}
yy,xx=np.mgrid[0:PH,0:W].astype(np.float32); vin=1-.42*np.clip((((xx-W/2)/(W/2))**2*.75+((yy-PH/2)/(PH/2))**2*.55),0,1)**1.5; vin=vin[...,None]
def grade(a,forte=1.0): # contraste, sombra fria, luz quente
    x=a.astype(np.float32)/255; x=np.clip((x-.035)*1.06,0,1); s=x*x*(3-2*x); x=x*(1-.5*forte)+s*.5*forte; l=x.mean(2,keepdims=True); x=l+(x-l)*1.08; x+=np.array([.018,.006,-.012],np.float32)*(1-l)*(1-l)+np.array([-.02,.004,.022],np.float32)*l*l; return np.clip(x,0,1)*vin
def zoom(x,z,dx=0,dy=0): M=np.float32([[z,0,W/2*(1-z)+dx],[0,z,PH/2*(1-z)+dy]]); return cv2.warpAffine(x,M,(W,PH),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
cont={n:len([f for f in os.listdir(f'f/{n}') if f.endswith('.jpg')]) for _,n,_,_ in T if n and os.path.isdir(f'f/{n}')}
if os.path.isdir('f/fundo'): cont['fundo']=len([f for f in os.listdir('f/fundo') if f.endswith('.jpg')])
def quadro(n,i): 
    if n not in cont: return np.zeros((PH,W,3),np.float32)
    return grade(cv2.imread(f'f/{n}/{min(max(i,0),cont[n]-1):04d}.jpg'),1.25 if n in('ceu','corrente') else 1)
def poetexto(x,s,a,esc=1,y=.79):
    m=MT[s]; 
    if esc!=1: m=cv2.resize(m,None,fx=esc,fy=esc,interpolation=cv2.INTER_LINEAR)
    h,w=m.shape; X=(W-w)//2; Y=int(PH*y-h/2); Y=min(Y,PH-h); r=x[Y:Y+h,X:X+w]; sb=cv2.GaussianBlur(m,(0,0),9)[...,None]; r*=1-np.clip(sb*1.7,0,.8)*a; r[:]=r*(1-m[...,None]*a)+np.array([.94,.98,1.0],np.float32)*m[...,None]*a
# ---------- logo: o nome embaixo, o reflexo dele em cima, porque o mar está em cima ----------
LG=texto('O Mar de Cima',124,5); SUB=texto('Olhe para cima',30,4); SUB2=texto('PC e Android',24,2)
def ruido(w,h,e,sem): r=np.random.default_rng(sem).random((h//e+3,w//e+3)).astype(np.float32); return cv2.resize(r,(w,h),interpolation=cv2.INTER_CUBIC)
R1,R2=ruido(W*2,H,46,1),ruido(W*2,H,30,2)
def logo(t):
    gy,gx=np.mgrid[0:H,0:W].astype(np.float32); s=int(t*26); c=np.abs(R1[:,s:s+W]-R2[:,W-s-90:2*W-s-90]); c=np.clip(1-c*9,0,1)**2; sup=np.clip(1.06-gy/(H*.74),0,1)[...,None]; bg=cv2.imread(f"f/fundo/{min(int(t*FPS),cont['fundo']-1):04d}.jpg") if 'fundo' in cont else np.zeros((PH,W,3),np.uint8); bg=cv2.resize(bg,(int(W*H/PH),H))[:,160:160+W].astype(np.float32)/255; l=bg.mean(2,keepdims=True); x=(bg*.55+l*np.array([1.0,.72,.34])*.6)**1.25*sup**1.5*.85
    ra=np.zeros((H,W),np.float32)
    for k,(a,l) in enumerate(((.18,60),(.34,34),(.5,90),(.63,40),(.8,70))): cx=W*a+ (gy*.22)*(a-.5)*2+np.sin(t*.4+k)*14; ra+=np.exp(-((gx-cx)/(l*(1+gy/H)))**2)*np.clip(1-gy/(H*.95),0,1)*(.5+.5*np.sin(t*.7+k*2))
    x+=np.array([.55,.5,.28])*(ra*.13)[...,None]; z=1.05-.05*(1-np.exp(-t*1.1)); m=cv2.resize(LG,None,fx=z,fy=z,interpolation=cv2.INTER_LINEAR); h,w=m.shape; X=(W-w)//2; Y=int(H*.545-h/2)
    bri=np.zeros((h,w),np.float32); u=(np.arange(w)/w)[None,:]; bri+=np.exp(-((u-(t*.34-.15)+np.linspace(-.05,.05,h)[:,None])/.07)**2); cor=np.array([.93,.97,1.0])*(.97)+np.array([.3,.2,.0])*c[Y:Y+h,X:X+w][...,None]*.25; 
    gl=cv2.GaussianBlur(m,(0,0),16)[...,None]; x[Y:Y+h,X:X+w]+=gl*np.array([.75,.62,.25])*(.34+1.3*np.exp(-t*2.4)); x[Y:Y+h,X:X+w]=x[Y:Y+h,X:X+w]*(1-m[...,None])+m[...,None]*np.clip(cor+bri[...,None]*.25,0,1.2)
    f=m[::-1].copy(); mx,my=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32)); am=(h-my)/h; f=cv2.remap(f,(mx+np.sin(my*.22+t*2.6)*(1.5+7*am)+np.sin(my*.09-t*1.7)*4*am).astype(np.float32),my.astype(np.float32),cv2.INTER_LINEAR); Yr=Y-int(h*.50); fd=(my/h)**1.1; x[Yr:Yr+h,X:X+w]+=(f*fd)[...,None]*np.array([.72,.6,.25])*.50*min(1,t*1.2)
    a=np.clip((t-2.15)/.5,0,1); h2,w2=SUB.shape; X2=(W-w2)//2; Y2=int(H*.70-h2/2); q=SUB[...,None]*a; x[Y2:Y2+h2,X2:X2+w2]=x[Y2:Y2+h2,X2:X2+w2]*(1-q)+q*np.array([.55,.80,1.0]); a=np.clip((t-3.4)/.6,0,1); h2,w2=SUB2.shape; X2=(W-w2)//2; Y2=int(H*.80-h2/2); x[Y2:Y2+h2,X2:X2+w2]+=SUB2[...,None]*a*np.array([.62,.62,.56])
    x+=np.exp(-t*7)*np.array([1.0,.95,.8]); x*=np.clip((6.25-t)/1.0,0,1); return x
def frame(i):
    t=i/FPS; k=max(j for j,c in enumerate(T) if c[0]<=t+1e-6); t0,n,o,e=T[k]; fim=T[k+1][0] if k+1<len(T) else 60; out=np.zeros((H,W,3),np.float32)
    if n is None: return logo(t-53.75) if t>=53.75-1e-6 else out
    r=i-round(t0*FPS); d=round((fim-t0)*FPS); x=quadro(n,o+r); sac=0; z=1
    if e=='preto': x*=min(1,(r+1)/40)**1.6
    if e=='funde' and r<16: a=r/16; a=a*a*(3-2*a); p=T[k-1]; x=zoom(quadro(p[1],10**6),1+.0009*r)*(1-a)+x*a
    if e=='soco': z=1+.085*np.exp(-r*.55); sac=7*np.exp(-r*.42); x=x+np.exp(-r*1.5)*(.16 if t<47 else .30)
    if e=='flash': z=1+.10*np.exp(-r*.38); sac=13*np.exp(-r*.26)
    if t>=37.5 and n in('moreia','engasgo','cidade','cepa','casco'): sac+=2.2*np.exp(-((r-5)/9)**2)
    if n=='quebra': sac+=5*np.exp(-r*.07)
    pr=T[k+1][3] if k+1<len(T) else ''
    if e=='chicote' and r<4: L=[150,86,40,16][r]; x=cv2.blur(zoom(x,1.12,[90,46,18,5][r]),(L,1))
    if pr=='chicote' and d-r<=3: j=d-r; L=[0,150,70,26][j]; x=cv2.blur(zoom(x,1.12,-[0,90,40,14][j]),(L,1))
    if e=='agua' and r<14: a=np.exp(-r*.28); mx,my=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(PH,dtype=np.float32)); x=cv2.remap(x,(mx+np.sin(my*.05+r*.9)*26*a).astype(np.float32),(my+np.sin(mx*.03+r*.7)*16*a).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT); x=x*(1-a*.75)+np.array([1,.95,.78],np.float32)*a*.75
    if z>1.001 or sac>.3: zz=z+sac*.0035; x=zoom(x,zz,rng.uniform(-1,1)*sac,rng.uniform(-1,1)*sac)
    if e=='flash': a=np.exp(-r*.42); x=x*(1-a*.9)+a*.9
    if n=='quebra': a=np.clip((r-20)/10,0,1)**2; x=x*(1-a)+a
    for a0,a1,s in TX:
        if a0<=t<a1: rap=.16 if t>17.4 else .55; a=min(1,(t-a0)/rap+.02)*min(1,(a1-t)/(.14 if t>17.4 else .5)); poetexto(x,s,a*a*(3-2*a),1+.035*(t-a0)/(a1-a0),.895 if n in('iuna','casco','mare') else .79)
    x=x+rng.normal(0,.0055,(PH,W,1)).astype(np.float32); out[Y0:Y0+PH]=x; return out
if __name__=='__main__':
    if sys.argv[1]=='ver':
        os.makedirs('v',exist_ok=True); [cv2.imwrite(f'v/{float(s):07.3f}.jpg',np.clip(frame(round(float(s)*FPS))*255,0,255).astype(np.uint8)) for s in sys.argv[2:]]
    else:
        p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -crf 20 -preset slow -maxrate 7M -bufsize 14M -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 v_tmp.mp4',shell=True,stdin=subprocess.PIPE)
        for i in range(60*FPS): p.stdin.write(np.clip(frame(i)*255,0,255).astype(np.uint8).tobytes())
        p.stdin.close(); assert p.wait()==0; os.rename('v_tmp.mp4','video.mp4')
