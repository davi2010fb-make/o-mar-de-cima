// Monta o jogo: junta as partes, embute os modelos e passa o esbuild com tree shaking
// (só entra no arquivo final o pedaço do three.js que o jogo realmente usa; nada é baixado ao abrir).
// Uso: node montar.mjs [pasta node_modules]
import fs from 'fs'; import path from 'path'; import { gzipSync } from 'zlib'; import { pathToFileURL, fileURLToPath } from 'url';
const aqui = path.dirname(fileURLToPath(import.meta.url)), nm = path.resolve(process.argv[2] || path.join(aqui, '../node_modules')), le = f => fs.readFileSync(path.join(aqui, f), 'utf8');
const { build } = await import(pathToFileURL(nm + '/esbuild/lib/main.js').href);
const partes = fs.readdirSync(aqui).filter(f => /^\d\d-.*\.js$/.test(f)).sort();
const teste = le('teste-api.txt').trim();
const js = `import * as THREE0 from 'three';const THREE={...USO};const falha=e=>{const m=document.getElementById("cmsg");if(m)m.textContent="Não consegui abrir o jogo neste aparelho: "+(e&&e.message||e);console.error(e)};const PARAM_Q=window.FORCA_Q??null;\n` + partes.map(f => `// ---------- ${f} ----------\n` + le(f)).join('\n') + `\ntry{await inicia()}catch(e){falha(e)}\n${teste}`;
const usados = [...new Set([...js.matchAll(/THREE\.([A-Za-z0-9_]+)/g)].map(m => m[1]))];
const fonte = js.replace("import * as THREE0 from 'three';const THREE={...USO};", `import {${usados.join(',')}} from 'three';const THREE={${usados.join(',')}};`);
const r = await build({ stdin: { contents: fonte, resolveDir: path.dirname(nm), loader: 'js' }, bundle: true, minify: !process.env.NOMES, treeShaking: true, format: 'esm', target: 'es2022', write: false, nodePaths: [nm], metafile: true, legalComments: 'inline', logLevel: 'error' });
// o gzip rende muito mais com as diferenças entre vértices vizinhos e com os bytes altos e baixos separados; 10-nucleo.js desfaz ao abrir, sem perda
function espreme(buf, json) {
  const saida = Buffer.from(buf), faixa = (o, n, c, t) => { const r = Buffer.alloc(n * c * t); let p = 0; for (let k = 0; k < c; k++) { let a = 0; const v = []; for (let i = 0; i < n; i++) { const x = t === 2 ? buf.readUInt16LE(o + (i * c + k) * 2) : buf[o + i * c + k]; v.push((x - a) & (t === 2 ? 65535 : 255)); a = x; } if (t === 2) { for (const d of v) { const z = d < 32768 ? d * 2 : (65535 - d) * 2 + 1; r[p] = z & 255; r[p++ + n] = z >> 8; } p += n; } else for (const d of v) r[p++] = d; } r.copy(saida, o); };
  for (const m of Object.values(json)) for (const p of m.p) { let o = p.o; const n = p.nv; faixa(o, n, 4, 2); o += n * 8; for (let i = 0; i < 3 + (m.os ? 2 : 0); i++) { faixa(o, n, 4, 1); o += n * 4; } if (p.t) { faixa(o, n, 2, 2); o += n * 4; } faixa(o, p.ni, 1, 2); for (const l of p.l || []) if (l) faixa(l[0], l[1], 1, 2); }
  return saida;
}
const cod = r.outputFiles[0].text.replace(/<\/script/g, '<\\/script'), t = Object.values(r.metafile.outputs)[0].inputs; let th = 0, jo = 0; for (const k in t) k.includes('three') ? th += t[k].bytesInOutput : jo += t[k].bytesInOutput;
const fb = p => fs.readFileSync(nm + '/@fontsource/' + p).toString('base64'), fontes = `@font-face{font-family:Forum;src:url(data:font/woff2;base64,${fb('forum/files/forum-latin-400-normal.woff2')})}` + [500, 700, 800].map(w => `@font-face{font-family:"Alegreya Sans";font-weight:${w};src:url(data:font/woff2;base64,${fb(`alegreya-sans/files/alegreya-sans-latin-${w}-normal.woff2`)})}`).join('');
fs.writeFileSync(process.env.SAIDA || path.join(aqui, '../index.html'), le('00-pagina.html').replace(/<link rel="preconnect"[^>]*><link rel="stylesheet"[^>]*>/, '').replace('<style>', '<style>' + fontes) + `<script type="application/json" id="mj">${fs.readFileSync(aqui + '/../modelos.json', 'utf8')}</script><script type="text/plain" id="mb">${gzipSync(espreme(Buffer.from(fs.readFileSync(aqui + '/../modelos.b64', 'utf8').trim(), 'base64'), JSON.parse(fs.readFileSync(aqui + '/../modelos.json', 'utf8'))), { level: 9 }).toString('base64')}</script>${fs.readdirSync(aqui + '/../texturas').filter(f => f.endsWith('.webp')).map(f => `<script type="text/plain" data-tx="${f.slice(0, -5)}">${fs.readFileSync(aqui + '/../texturas/' + f).toString('base64')}</script>`).join('')}\n<script type="module">\n${cod}</script></body></html>`);
console.log('MONTADO', usados.length, 'peças do three.js |', (th / 1024).toFixed(0), 'KB three |', (jo / 1024).toFixed(0), 'KB jogo');
