// Extrai DB, ED, DBR, PROMPTS do HTML bruto do acervo para JSON completo (sem depender do site).
// Uso: node ferramentas/extrair_acervo.mjs <pagina-bruta.html> <pasta-saida>
import fs from 'node:fs';
const [,, entrada, saida] = process.argv;
const html = fs.readFileSync(entrada, 'utf8');
function recortar(html, nome) {
  const m = new RegExp(`const\\s+${nome}\\s*=\\s*(?:/\\*[\\s\\S]*?\\*/\\s*)?`).exec(html);
  if (!m) throw new Error(`constante ${nome} nao encontrada`);
  const ini = m.index + m[0].length, abre = html[ini], fecha = { '{': '}', '[': ']' }[abre];
  let prof = 0, s = false, esc = false, aspa = '';
  for (let i = ini; i < html.length; i++) {
    const c = html[i];
    if (s) { if (esc) esc = false; else if (c === '\\') esc = true; else if (c === aspa) s = false; continue; }
    if (c === '"' || c === "'") { s = true; aspa = c; continue; }
    if (c === abre) prof++; else if (c === fecha && --prof === 0) return html.slice(ini, i + 1);
  }
  throw new Error(`constante ${nome} nao fecha`);
}
fs.mkdirSync(saida, { recursive: true });
for (const nome of ['DB', 'ED', 'DBR', 'PROMPTS']) {
  try { const d = JSON.parse(recortar(html, nome)); fs.writeFileSync(`${saida}/${nome}.json`, JSON.stringify(d)); console.log(nome, 'ok', fs.statSync(`${saida}/${nome}.json`).size, 'bytes'); }
  catch (e) { console.log(nome, 'ERRO', e.message); }
}
