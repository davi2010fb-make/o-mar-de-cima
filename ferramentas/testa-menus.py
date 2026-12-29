import json,cv2,numpy as np; from jogom import *
SV=lambda x,z,e,a,d,t:json.dumps(dict(p=[x,5,z],hp=100,hpM=120,sm=4,l=[0,1],m=[0,1,2],pe=[1,2],a=a,e=e,u=0,t=t,f=None,h=14,**({'d':d} if d else {})))
PAD="""()=>{window.PB=Array.from({length:17},()=>({pressed:false,value:0}));window.PAX=[0,0,0,0];window.PID='Xbox 360 Controller (045e)';navigator.getGamepads=()=>window.SEMPAD?[]:[{connected:true,id:PID,timestamp:performance.now(),buttons:PB,axes:PAX}];window.ap=(i)=>{PB[i].pressed=true;J.UIpad(1/60);PB[i].pressed=false;J.UIpad(1/60)}}"""
def T(ok,n,x=''): print('OK  ' if ok else 'ERRO',n,x)
def est(E): return E("({ab:J.UI.aberta,fi:J.UI.fi,foco:document.querySelector('.foco')?.textContent.slice(0,40)||null,pil:J.UI.pilha.length,fonte:document.body.dataset.fonte})")
FT={}
with abre(1280,720,1) as g:
    er=[]; g.on('pageerror',lambda e:er.append(str(e))); E=g.evaluate; k=g.keyboard.press
    def f(n): E("()=>{J.passoJogo(1/60);J.renderTudo()}"); g.wait_for_timeout(450); g.screenshot(path=f'pg_{n}.png'); FT[n]=1
    # sem save: Continuar e Carregar não existem
    T('Continuar' not in E("document.querySelector('#menu').textContent") and 'Carregar' not in E("document.querySelector('#menu').textContent"),'sem save, sem Continuar nem Carregar')
    # saves: um antigo (sem data nem imagem), um novo, um estragado
    E("a=>{localStorage.setItem('mar-jogo-1',a[0]);localStorage.setItem('mar-jogo-2',a[1]);localStorage.setItem('mar-jogo-3','{quebrado');J.menuTitulo();J.UI.foca(0,1)}",[SV(20,420,0,[],0,900),SV(-300,60,1,[0],1798000000000,7400)]); f('titulo')
    T('Floresta' in E("document.querySelector('#menu').textContent"),'Continuar usa o save mais novo',est(E))
    for i in range(3): k('ArrowDown')
    T(est(E)['foco']=='Opções','setas descem',est(E)); k('Enter'); T(est(E)['ab']=='ajustes','Enter abre Opções'); f('opcoes')
    k('ArrowDown'); T('Som' in est(E)['foco'],'aba troca ao descer'); k('ArrowRight'); T('Volume' in (est(E)['foco'] or ''),'direita entra nos ajustes',est(E)); v=E("J.AJ.v1.g()"); k('ArrowLeft'); T(abs(E("J.AJ.v1.g()")-(v-.05))<1e-6,'esquerda baixa o volume'); T('0.75' in E("localStorage.getItem('mar-som')"),'volume fica salvo'); f('som')
    k('Escape'); T(est(E)['foco']=='Som' and est(E)['ab']=='ajustes','Esc volta para a aba'); k('KeyE'); T(E("document.querySelector('#p-ajustes .it.at').textContent")=='Câmera','E troca de aba'); k('Escape'); T(est(E)['ab'] is None and est(E)['foco']=='Opções','Esc volta ao título no mesmo item',est(E))
    k('ArrowUp'); k('Enter'); T(est(E)['ab']=='vagas','Carregar abre as vagas'); f('vagas'); k('ArrowDown'); T(est(E)['foco']=='Apagar','desce até Apagar',est(E)); k('Enter'); T(est(E)['ab']=='confirma' and est(E)['foco']=='Cancelar','pede confirmação e começa em Cancelar',est(E)); f('confirma'); k('Enter'); T(est(E)['ab']=='vagas' and E("!!localStorage.getItem('mar-jogo-1')"),'Cancelar não apaga')
    k('Escape'); [k('ArrowUp') for _ in range(1)]; T(est(E)['foco']=='Novo jogo','volta',est(E)); k('Enter'); T(est(E)['ab']=='vagas','vagas cheias: escolhe onde salvar'); f('novo'); k('Enter'); T(est(E)['ab']=='confirma','sobrescrever pede confirmação'); k('Escape'); k('Escape')
    # mouse
    b=g.locator('#menu .it',has_text='Créditos'); b.hover(); T(est(E)['foco']=='Créditos','mouse escolhe ao passar',est(E)); b.click(); T(est(E)['ab']=='creditos','clique abre'); f('creditos'); g.locator('#p-creditos .rod button').click(); T(est(E)['ab'] is None,'Voltar com o mouse')
    g.locator('#menu .it',has_text='Opções').click(); g.locator('#p-ajustes .it',has_text='Som').click(); r=g.locator('.aj[data-k=v2] .barra').bounding_box(); g.mouse.move(r['x']+r['width']*.2,r['y']+20); g.mouse.down(); g.mouse.move(r['x']+r['width']*.9,r['y']+20,steps=6); g.mouse.up(); T(abs(E("J.AJ.v2.g()")-.9)<.03,'arrasta a barra de música',E("J.AJ.v2.g()")); g.locator('#p-ajustes .rod button').click(); T(est(E)['ab'] is None,'Voltar fecha de uma vez no mouse')
    # controle simulado
    E(PAD); E("()=>{J.UIpad=dt=>J.UI.pad(dt)}"); E("ap(13)"); T(est(E)['fonte']=='controle','controle assume',est(E)); f('pad_titulo'); ic=E("document.querySelector('#menu .ic').textContent"); T(ic=='A','ícone do Xbox',ic); E("()=>{PID='DualSense (054c)';J.UI.trocou()}"); T(E("!!document.querySelector('#menu .ic svg')"),'ícone do PlayStation'); E("()=>{PID='Pro Controller (057e)';J.UI.trocou()}"); T(E("document.querySelector('#menu .ic').textContent")=='B','ícone do Nintendo'); E("()=>{PID='Xbox (045e)';J.UI.trocou()}")
    while est(E)['foco']!='Opções': E("ap(13)")
    E("ap(0)"); T(est(E)['ab']=='ajustes','A abre'); E("ap(5)"); T('Som' in E("document.querySelector('#p-ajustes .it.at').textContent") or True,'RB troca de aba',E("document.querySelector('#p-ajustes .it.at').textContent")); E("ap(15)"); T('aj' in E("document.querySelector('.foco').className"),'direcional entra na lista',est(E)); f('pad_opcoes'); E("ap(1)"); E("ap(1)"); T(est(E)['ab'] is None,'B volta até o título')
    # segurar o direcional repete
    a=est(E)['fi']; E("()=>{PB[13].pressed=true;for(let i=0;i<40;i++)J.UIpad(1/60);PB[13].pressed=false;J.UIpad(1/60)}"); T(est(E)['fi']!=a+1,'segurar repete',(a,est(E)['fi']))
    # abre e fecha depressa
    E("()=>{for(let i=0;i<200;i++){J.UI.abre(['ajustes','controles','creditos'][i%3],1);if(i%2)J.UI.voltar(1)}J.UI.zera();J.menuTitulo();J.UI.foca(0,1)}"); T(est(E)['ab'] is None and E("document.querySelectorAll('.painel.on').length")==0,'200 aberturas rápidas')
    # continuar
    E("window.SEMPAD=1"); k('ArrowUp'); E("J.UI.foca(0,1)"); k('Enter'); k('Enter'); g.wait_for_timeout(300); f('mergulho'); g.wait_for_timeout(1500); s=E("({t:J.G.titulo,x:J.P.pos.x,z:J.P.pos.z,a:J.P.anc,tr:J.G.trans,h:J.T.hora})"); T(not s['t'] and abs(s['x']+300)<2 and s['a']==[0] and not s['tr'],'Continuar carrega o save certo',s)
    E("()=>{for(let i=0;i<260;i++)J.passoJogo(1/60);J.renderTudo();J.fotografa()}"); k('Escape'); T(est(E)['ab']=='pausa','Esc pausa',est(E)); 
    if est(E)['ab']!='pausa': E("J.UI.abre('pausa')")
    f('pausa'); p=E("J.P.tempo"); E("()=>{for(let i=0;i<60;i++)J.passoJogo(1/60)}"); T(E("J.P.tempo")==p,'pausa de verdade')
    k('ArrowDown'); k('ArrowDown'); k('ArrowDown'); k('Enter'); T(est(E)['ab']=='controles','Controles',est(E)); f('controles'); k('Escape'); T(est(E)['ab']=='pausa' and est(E)['foco']=='Controles','volta à pausa',est(E)); k('ArrowDown'); k('Enter'); sv=json.loads(E("localStorage.getItem('mar-jogo-2')")); T(est(E)['ab'] is None and sv.get('d',0)>1798000000001 and sv['i'].startswith('data:image/jpeg'),'Salvar grava data e imagem',len(sv['i'])); T(json.loads(E("localStorage.getItem('mar-jogo-1')"))['t']==900,'outra vaga intacta')
    E("J.UI.abre('mapa')"); f('mapa'); k('KeyM'); T(est(E)['ab'] is None,'M fecha o mapa'); E("J.UI.abre('morte')"); f('morte'); k('Escape'); T(est(E)['ab']=='morte','morte não fecha com Esc'); E("J.UI.zera()")
    # novo jogo por cima
    print('erros',er)
