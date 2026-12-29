// ===== Menu dentro do jogo: seções, missões, painel que some na exploração e volta ao título =====
// Agenda em tempo de jogo: o que está marcado para acontecer espera junto quando o jogo pausa.
const agenda = []; const depois = (s, f) => agenda.push({ s, f }); function passoAgenda(dt) { for (let i = agenda.length; i--;) if ((agenda[i].s -= dt) <= 0) agenda.splice(i, 1)[0].f(); }

const SECOES = [['mapa', 'Mapa'], ['bolsa', 'Inventário'], ['missoes', 'Missões'], ['ajustes', 'Opções']];
const barraSecoes = () => G.titulo || !SECOES.some(s => s[0] === UI.aberta) ? '' : `<nav class="secoes"><span>${icone('abaE')}</span>${SECOES.map(([k, n]) => `<button tabindex="-1" data-f="secao" data-k="${k}"${k === UI.aberta ? ' class="at" aria-current="page"' : ''}>${n}</button>`).join('')}<span>${icone('abaD')}</span></nav>`;
function abreSecao(k) { if (k === UI.aberta) return; $('#p-' + UI.aberta)?.classList.remove('on'); if (UI.aberta === 'pausa') UI.pilha.push(['pausa', UI.fi]); UI.aberta = k; UI.pinta(k); $('#p-' + k).classList.add('on'); UI.agua(); Som.ui('ok'); UI.foca(UI.inicial(), 1); }
function trocaSecao(d) { const i = SECOES.findIndex(s => s[0] === UI.aberta); abreSecao(SECOES[i < 0 ? (d > 0 ? 0 : SECOES.length - 1) : (i + d + SECOES.length) % SECOES.length][0]); }

// ----- missões: tudo sai do estado real do jogo -----
const perto1 = L => { let b = null, m = 1e9; for (const o of L) { const d = hyp(o.x - P.pos.x, o.z - P.pos.z); if (d < m) { m = d; b = o; } } return b; };
const NOMEA = ['Floresta de Coral', 'Cemitério de Navios', 'Espelho de Sal'];
const MISSOES = [
  { id: 'hist', n: 'Quem ergueu o mar', curto: '', feita: () => P.etapa === 3, desc: () => ['Você procurava seu irmão, Caíque, e caiu no fundo com um barco inteiro em volta. Um faroleiro chama da vila.', 'Três correntes seguram o oceano no céu. Cada âncora tem alguém morto de guarda.', 'As três correntes caíram. No platô do centro, alguém ainda segura o mar sozinha.', P.final === 'solta' ? 'Você soltou o mar, e ela pôde descansar.' : 'Você ficou, e agora o peso é dividido por dois.'][P.etapa],
    passo: () => ['Fale com Baltazar na Vila da Quilha', 'Quebre as âncoras: siga as correntes que sobem até o mar', 'Suba ao Trono, no centro da ilha', 'Explore à vontade'][P.etapa], passos: () => [['Falar com o faroleiro Baltazar', P.etapa > 0], ...NOMEA.map((n, i) => [`Quebrar a âncora da região ${n}`, P.anc.includes(i)]), ['Subir ao Trono', P.etapa > 2]], alvos: () => P.etapa === 0 ? [VILA] : P.etapa === 1 ? ancObj.filter(a => !a.ok) : P.etapa === 2 ? [TRONO] : [], cor: '#ff6f52' },
  { id: 'pag', n: 'As folhas da mãe', feita: () => P.mem.length >= 8, desc: () => 'Folhas molhadas com letra de mulher, guardadas em conchas pela ilha. Baltazar acha que são para você.', passo: () => 'Procure conchas com folhas', tem: () => [P.mem.length, 8], alvos: () => { const o = perto1(memObj.filter(o => !P.mem.includes(o.i))); return o ? [o] : []; }, cor: '#dcf5f0' },
  { id: 'per', n: 'Pérolas que o mar deixou cair', feita: () => P.per.length >= 16, desc: () => 'Brilham nas ilhas soltas no ar, em cima e embaixo delas. A cada quatro, seu corpo aguenta mais.', passo: () => 'Suba às ilhas do céu', tem: () => [P.per.length, 16], alvos: () => { const o = perto1(perObj.filter(o => !P.per.includes(o.i))); return o ? [o] : []; }, cor: '#ffb9a0' },
  { id: 'far', n: 'Faróis apagados', feita: () => P.lamp.length >= LAMPADAS.length, desc: () => 'Baltazar já não alcança todos os faróis. Aceso, cada um vira descanso e lugar para onde voltar.', passo: () => 'Acenda os faróis da ilha', tem: () => [P.lamp.length, LAMPADAS.length], alvos: () => { const o = perto1(lampObj.filter(o => !o.on)); return o ? [o] : []; }, cor: '#49d9cf' }
];
const missaoAtual = () => MISSOES.find(m => m.id === P.segue && !m.feita()) || MISSOES[0];
const alvosRumo = () => { const m = missaoAtual(); return m.alvos().map(a => ({ x: a.x, z: a.z, cor: m.cor })); };
Object.assign(PAGINAS, {
  missoes(c) {
    const k = UI.aba.missoes ??= Math.max(0, MISSOES.indexOf(missaoAtual())), m = MISSOES[k], ok = m.feita(), seg = missaoAtual() === m && !ok, t = m.tem?.(), a = m.alvos()[0];
    pagina(c, 'Missões', abas(MISSOES.map(x => x.n + `<small>${x.feita() ? 'concluída' : missaoAtual() === x ? 'seguindo agora' : x.tem ? `${x.tem()[0]} de ${x.tem()[1]}` : 'principal'}</small>`), k, 'aba') + `<div class="ficha"><h3>${m.n}</h3><p>${m.desc()}</p>${m.passos ? `<ul class="passos">${m.passos().map(([x, f]) => `<li${f ? ' class="ok"' : ''}>${x}</li>`).join('')}</ul>` : ''}${t ? `<div class="prog"><u style="width:${t[0] / t[1] * 100}%"></u></div><p>${t[0]} de ${t[1]}</p>` : ''}${ok ? '<p>Concluída.</p>' : `<p><b>Agora:</b> ${m.passo()}${a ? `, a ${Math.round(hyp(a.x - P.pos.x, a.z - P.pos.z))} m` : ''}</p>${seg ? '<p>O rumo no alto da tela aponta para ela.</p>' : `<button class="op p" data-f="segue" data-k="${m.id}">Seguir esta missão</button>`}`}</div>`, rodape(), 1);
  },
  bolsa(c) { const L = [['Sabre de Iúna', 'Quatro golpes em sequência. O último derruba.'], ['Arpão da manopla', 'Prende em aros, baleias e inimigos. Puxa os leves e leva você até os pesados.'], ['Soro', `${P.soro} de ${P.soroM} doses. Cada uma devolve boa parte da vida.`], ['Pérolas', `${P.per.length} de 16. A cada quatro, a vida aumenta.`], ...P.mem.map(i => [MEMORIAS[i][2], MEMORIAS[i][3]])], k = Math.min(UI.aba.bolsa ??= 0, L.length - 1); pagina(c, 'Inventário', abas(L.map(l => l[0]), k, 'aba') + `<div class="ficha"><h3>${L[k][0]}</h3><p>${L[k][1]}</p>${k === 2 && P.soro > 0 && P.hp < P.hpM && P.est === 'chao' ? '<button class="op p" data-f="usasoro">Usar uma dose</button>' : ''}</div>`, rodape(), 1); },
  mapa(c) { pagina(c, 'Mapa', `<div id="mapac"><canvas id="cmapa" width="900" height="900"></canvas><div class="ficha"><h3>${ondeFica(P.pos.x, P.pos.z)}</h3><p>${missaoAtual().passo()}</p>${lampObj.some(l => l.on) && !G.chefe ? '<p><b>Voltar a um farol aceso</b></p>' : ''}<div class="li">${G.chefe ? '' : lampObj.filter(l => l.on).map(l => `<button class="op" data-f="via" data-i="${l.i}">${l.n}</button>`).join('')}</div></div></div>`, rodape()); pintaMapa($('#cmapa')); }
});
Object.assign(FAZ, {
  secao: b => abreSecao(b.dataset.k), missoes: () => abreSecao('missoes'), bolsa: () => abreSecao('bolsa'), mapa: () => abreSecao('mapa'),
  segue(b) { P.segue = b.dataset.k; Som.ui('ok'); UI.pinta('missoes'); UI.foca(UI.inicial(), 1); hs = ''; HUD.obj = 9; },
  usasoro() { UI.fecha(); I.kb.cura = 1; depois(.1, () => I.kb.cura = 0); },
  titulo() { const g = guardaFunciona(); UI.pergunta({ t: 'Voltar ao título?', p: G.cena ? 'A cena vai ser interrompida.' : g ? 'O jogo é salvo antes de sair.' : 'Este aparelho não deixa salvar. O que você fez agora vai se perder.', sim: g ? 'Salvar e sair' : 'Sair sem salvar', nao: 'Continuar jogando', f: () => mergulha(voltaTitulo) }); }
});

// ----- painel do jogo: aparece quando é útil -----
const HUD = { vida: 0, obj: 9, ant: '', par: 0 };
function aplicaHUD() { const r = document.documentElement.style; r.setProperty('--hk', I.cfg.htam ?? 1); r.setProperty('--ho', I.cfg.hop ?? 1); document.body.classList.toggle('hud-nunca', I.cfg.hmodo === 'nunca'); } aplicaHUD();
function visHUD(dt) {
  const m = I.cfg.hmodo ?? 'auto', luta = P.alerta > 0 || !!G.chefe || !!G.lock || inimigos.some(e => e.vivo && e.o && e.est !== 'ocioso' && e.est !== 'volta' && e.est !== 'dorme' && hyp(e.pos.x - P.pos.x, e.pos.z - P.pos.z) < 26), sp = hyp(P.vel.x, P.vel.z), a = [Math.round(P.hp), P.pr, P.soro, P.hpM, P.soroM].join(), b = [P.etapa, P.anc.length, P.per.length, P.mem.length, P.lamp.length, P.segue].join();
  HUD.par = sp < .4 && P.est === 'chao' ? HUD.par + dt : 0; if (HUD.a !== a) { HUD.a = a; HUD.vida = 5; } if (HUD.b !== b) { HUD.b = b; HUD.obj = 9; } HUD.vida -= dt; HUD.obj -= dt;
  const s = m === 'sempre', n = m === 'nunca', v = !n && (s || luta || HUD.vida > 0 || P.hp < P.hpM * .6 || P.ar < 99 || HUD.par > 2), o = !n && (s || !luta && (HUD.obj > 0 || HUD.par > 2)), r = !n && (s || o || !!P.segue && !luta || HUD.obj > 0);
  $('#st').classList.toggle('ve', v); $('#obj').classList.toggle('ve', o); $('#bus').classList.toggle('ve', r);
}

// ----- mundo do zero: usado ao começar, carregar e voltar ao título -----
function zeraMundo() {
  agenda.length = 0; roteiro.length = 0; cena(0); Object.assign(P, { s: 1, est: 'chao', hp: 100, hpM: 100, soro: 3, soroM: 3, pr: 1, prX: 0, ar: 100, atk: null, rol: null, gancho: null, combo: 0, cura: 0, guarda: 0, tonta: 0, inv: 0, foco: 0, dano: 0, alerta: 0, pulos: 0, gira: 0, tVira: 0, tm: 0, lamp: [], mem: [], per: [], anc: [], etapa: 0, tempo: 0, final: undefined, ult: undefined, segue: null }); P.vel.set(0, 0, 0); P.pos.set(INICIO.x, H(INICIO.x, INICIO.z), INICIO.z); P.seg.copy(P.pos);
  FT.y = 0; G.lock = null; G.chefe = null; G.semVirar = true; G.chamou = 0; G.parada = G.lento = G.close = 0; UI.dic.clear(); for (const b of baus) b.aberto = 0; lampObj.forEach(l => l.on = false); ancObj.forEach(a => { a.ok = false; a.cai = 0; if (a.luta) a.falha(); a.L.forEach((l, k) => { l.y = a.y + 8.5 + k * 6.1; l.v = l.rx = l.vr = 0; }); a.vis(); }); reiniciaLuta(); T.alvo = 0; hs = ''; HUD.obj = 9; HUD.vida = 5; for (const s of ['#aviso', '#dica', '#leg', '#faixa']) $(s).style.opacity = 0; Som.combate(false, false);
}
function voltaTitulo() { salvar(); UI.zera(); document.body.classList.remove('jogo', 'cena'); if (document.pointerLockElement) document.exitPointerLock(); zeraMundo(); G.titulo = true; cam.alvo.copy(P.pos); abreTitulo(); $('#mare').classList.add('cobre'); }
