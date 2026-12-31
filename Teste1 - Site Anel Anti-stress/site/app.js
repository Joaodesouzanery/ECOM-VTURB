{
const PRICE = 32.90, NECK = 34.90, T3 = 65.90, T5 = 95.90;
const money = n => '$' + n.toFixed(2);
const esc = s => String(s).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));

const COLS = [
  {id:'everyday', name:'Everyday Spin', img:'img/c0.jpg', text:'Clean spinning bands you never take off.'},
  {id:'blooms', name:'Blooms & Charms', img:'img/c1.jpg', text:'Flowers, clovers, moons and hearts that turn.'},
  {id:'beads', name:'Beads & Chains', img:'img/c2.jpg', text:'Tiny beads and chains to roll between your fingers.'},
  {id:'necklaces', name:'Spin Necklaces', img:'img/neck2.jpg', text:'A pendant that spins, for a calm moment anywhere.'}
];
const R = (h,n,k,c,m,d,x={}) => Object.assign({h,n,k,c,m,d}, x);
const P = [
  R('sun-catcher','Sun Catcher','p9','blooms','Gold','A gold spinner with a ring of engraved sunflowers that turns with one touch.',{best:1,mac:1}),
  R('sunny-bee','Sunny Bee','n20','blooms','Gold & silver','An open sunflower ring with a tiny bee that spins around its petals.',{best:1}),
  R('lucky-spin','Lucky Spin','p2','blooms','Gold','Green enamel four-leaf clovers on a spinning gold band.',{best:1,mac:1}),
  R('slow-sunday','Slow Sunday','p0','everyday','Gold','A clean, polished gold spinner. The one you never take off.',{best:1,mac:1}),
  R('four-leaf','Four Leaf','n23','blooms','Gold','A sparkling clover that turns on a slim gold band.',{best:1}),
  R('little-loops','Little Loops','p4','beads','Rose gold','A thin rose gold ring with tiny beads that slide all the way around.',{best:1,mac:1}),
  R('butterfly-twirl','Butterfly Twirl','n22','blooms','Silver','An open ring with a lilac butterfly that spins on its wings.',{best:1}),
  R('deep-breath','Deep Breath','p1','everyday','Silver','A brushed silver spinner with a soft lined texture.',{best:1,mac:1}),
  R('daisy-twirl','Daisy Twirl','n21','blooms','Gold','A white enamel daisy that turns on an open gold band.',{best:1}),
  R('night-owl','Night Owl','p3','blooms','Silver','Moons and blue stones on a silver band that spins without a sound.',{best:1,mac:1}),
  R('sparkle-spin','Sparkle Spin','n15','everyday','Gold','A thin gold spinner with a full row of small clear stones.',{best:1}),
  R('sunflower-necklace','Sunflower Necklace','n37','necklaces','Gold','A sparkling sunflower pendant that spins on a fine gold chain.',{best:1,neck:1}),
  R('quiet-orbit','Quiet Orbit','p5','beads','Gold','A fine gold wire with five beads to roll between your fingers.',{mac:1}),
  R('steady-link','Steady Link','p6','beads','Silver','A silver band wrapped in a spinning curb chain.',{mac:1}),
  R('pearl-drift','Pearl Drift','p7','blooms','Rose gold','A ring of small pearls that turns around a thin rose gold band.',{fresh:1,mac:1}),
  R('little-hearts','Little Hearts','p11','blooms','Gold','A row of tiny engraved hearts on a spinning gold band.',{mac:1}),
  R('soft-focus','Soft Focus','p10','everyday','Rose gold','A slim rose gold spinner with a line of small clear stones.',{mac:1}),
  R('golden-hour','Golden Hour','p8','beads','Gold','A gold spinner wrapped in a fine chain that catches the light.',{mac:1}),
  R('rose-hour','Rose Hour','n12','everyday','Rose gold','A slim rose gold spinner with a soft frosted center.'),
  R('thin-line','Thin Line','n13','everyday','Gold','The thinnest gold spinner we make. Made for stacking.'),
  R('silver-hush','Silver Hush','n14','everyday','Silver','A slim silver spinner with a frosted band.'),
  R('crossed-paths','Crossed Paths','n16','everyday','Mixed metals','Two crossing bands in gold, rose gold and silver, one of them full of small stones.',{fresh:1}),
  R('glow-moon','Glow Moon','n17','everyday','Gold','Moons and stars in deep blue on a spinning gold band.'),
  R('rainbow-spin','Rainbow Spin','n18','everyday','Iridescent','A frosted spinner with a soft rainbow finish.',{fresh:1}),
  R('matte-spin','Matte Spin','n19','everyday','Silver','A wide brushed silver spinner with a quiet matte look.'),
  R('lucky-charm','Lucky Charm','n24','blooms','Gold','A sparkling heart clover that turns on a classic gold band.'),
  R('little-sun','Little Sun','n25','blooms','Gold','A small sun with a pearl center on an open gold band.'),
  R('evil-eye-spin','Evil Eye Spin','n26','blooms','Gold','Small blue evil eye charms around a spinning gold band.',{fresh:1}),
  R('boho-sun','Boho Sun','n27','blooms','Gold','A wide gold spinner engraved with suns and moons.'),
  R('starry-night','Starry Night','n28','blooms','Silver','A silver spinner with moon and star cutouts.'),
  R('geo-spark','Geo Spark','n29','blooms','Gold','A zigzag of gold and clear stones that spins around your finger.',{fresh:1}),
  R('silver-lace','Silver Lace','n30','blooms','Silver','A wide silver band with a soft lace pattern that turns.'),
  R('sun-catcher-silver','Sun Catcher Silver','n42','blooms','Silver','Our best seller in polished silver.',{fresh:1}),
  R('lucky-spin-silver','Lucky Spin Silver','n43','blooms','Silver','Green clovers on a spinning silver band.',{fresh:1}),
  R('little-hearts-rose','Little Hearts Rose','n44','blooms','Rose gold','Tiny engraved hearts on a rose gold spinner.',{fresh:1}),
  R('silver-beads','Silver Beads','n31','beads','Silver','An open silver ring with beads that slide from end to end.'),
  R('candy-beads','Candy Beads','n32','beads','Pastel','An open ring with soft pastel beads to roll and slide.',{fresh:1}),
  R('double-loop','Double Loop','n33','beads','Silver','Two silver wires with a cluster of sliding beads.'),
  R('coil-beads','Coil Beads','n34','beads','Gold','A gold coil with tiny beads that travel around your finger.'),
  R('breathe-wrap','Breathe Wrap','n35','beads','Silver','An open wrap ring engraved with "just breathe".'),
  R('rose-chain','Rose Chain','n36','beads','Rose gold','A rose gold spinner wrapped in a moving chain.',{fresh:1}),
  R('double-bloom-necklace','Double Bloom Necklace','n38','necklaces','Gold','A layered sunflower pendant that spins on a fine gold chain.',{neck:1,fresh:1}),
  R('starburst-necklace','Starburst Necklace','n39','necklaces','Gold','A gold starburst pendant with a sparkling center that spins.',{neck:1}),
  R('blossom-necklace','Blossom Necklace','n40','necklaces','Gold','A pink crystal blossom pendant that turns on its chain.',{neck:1,fresh:1}),
  R('breathe-necklace','Breathe Necklace','n41','necklaces','Gold','A slim gold bar pendant made for slow, calm breaths.',{neck:1})
];
const byH = h => P.find(p => p.h === h);
const imgs = p => p.neck ? [`img/${p.k}.jpg`, `img/${p.k}_h1.jpg`, `img/${p.k}_h2.jpg`]
  : [`img/${p.k}.jpg`, `img/${p.k}_h1.jpg`, `img/${p.k}_h2.jpg`, `img/${p.k}_h3.jpg`].concat(p.mac ? [`img/${p.k}_m.jpg`] : []);
const inCol = id => P.filter(p => p.c === id);
const pr = p => p && p.c === 'necklaces' ? NECK : PRICE;
const OFF5 = PRICE*3 - T5;
// bundle pricing: units sorted by price; each 5 = pay the 3 dearest minus $1.80; each 3 = pay the 2 dearest
function price(units) {
  const u = units.slice().sort((x,y)=>y.v-x.v); let total = 0, i = 0; const free = [];
  while (u.length - i >= 5) { const g = u.slice(i,i+5); total += g[0].v+g[1].v+g[2].v - (PRICE*3 - T5); free.push(g[3].h,g[4].h); i += 5; }
  if (u.length - i >= 3) { const g = u.slice(i,i+3); total += g[0].v+g[1].v + (T3 - 2*PRICE); free.push(g[2].h); i += 3; }
  for (; i < u.length; i++) total += u[i].v;
  return {total: Math.round(total*100)/100, free, full: u.reduce((s,x)=>s+x.v,0)};
}

/* ---------- nav ---------- */
const navItems = [['#shop-all','Shop All'],['#best-sellers','Best Sellers'],['#new-arrivals','New Arrivals'],['#collections','Collections']];
document.getElementById('navList').innerHTML = navItems.map(([h,t]) => t === 'Collections'
  ? `<li><a href="${h}">${t} ▾</a><div class="dd">${COLS.map(c=>`<a href="#collection-${c.id}">${c.name}</a>`).join('')}</div></li>`
  : `<li><a href="${h}">${t}</a></li>`).join('');
document.getElementById('ftShop').innerHTML = navItems.map(([h,t]) => `<li><a href="${h}">${t}</a></li>`).join('') + `<li><a href="#collection-necklaces">Spin necklaces</a></li>`;
const mnav = document.getElementById('mnav');
mnav.innerHTML = `<button id="mclose" aria-label="Close">×</button>` + navItems.map(([h,t]) => `<a href="${h}">${t}</a>`).join('') + `<div class="sm">${COLS.map(c=>`<a href="#collection-${c.id}">${c.name}</a>`).join('')}</div>`;

/* announcement rotation */


/* ---------- pieces ---------- */
const card = p => `<a class="card" href="#product-${p.h}">
  <div class="ph">${p.fresh ? '<span class="badge">New</span>' : ''}<img src="img/${p.k}.jpg" alt="${esc(p.n)}" loading="lazy"><img class="alt" src="img/${p.k}_h1.jpg" alt="" loading="lazy"><button class="qa" data-qa="${p.h}" aria-label="Add ${esc(p.n)} to cart">+</button></div>
  <h3>${esc(p.n)}</h3><div class="meta">${esc(p.m)}</div>
  <div class="pr">${money(pr(p))}</div></a>`;
const marquee = () => {
  const items = ['Buy 2, get 1 free','Free tracked shipping','30-day returns'];
  const row = items.map(t => `<span>${t}</span><i>✦</i>`).join('');
  return `<div class="marq" aria-label="${items.join(', ')}"><div>${row}${row}${row}${row}</div></div>`;
};
const banner = (img, title, text, pos) => `<section class="pbanner2"><div class="pb"><h1>${title}</h1><p>${text}</p></div><div class="pimg"><img src="${img}" alt="" style="object-position:${pos||'center'}"></div></section>`;
const tiers = () => `<div class="offers hc">
  <div class="of"><span class="of-n">Buy 2</span><span class="arr">&raquo;</span><span class="tag">Get 1 free</span><span class="of-p">${money(T3)}</span></div>
  <div class="of"><span class="of-n">Buy 3</span><span class="arr">&raquo;</span><span class="tag">Get 2 free</span><span class="of-p">${money(T5)}</span></div></div>`;
const TILEIMG = {everyday:'img/p0_h1.jpg', blooms:'img/n20_h3.jpg', beads:'img/n31_h1.jpg', necklaces:'img/neck_tile.jpg'};
const tiles = () => `<div class="tiles2">${COLS.map(c=>`<a class="tile2" href="#collection-${c.id}"><div class="ti"><img src="${TILEIMG[c.id]||c.img}" alt="${esc(c.name)}" loading="lazy"></div><div class="tt"><h3>${esc(c.name)}</h3><p>${esc(c.text)}</p><span>Shop ${inCol(c.id).length} pieces <i>→</i></span></div></a>`).join('')}</div>`;

/* ---------- views ---------- */
function home() {
  const best = P.filter(p => p.best && !p.neck).slice(0, 8), necks = P.filter(p => p.neck);
  return `
  <section class="hero promo"><video class="hero-vid" src="img/hero.mp4" poster="img/hero_poster.jpg" autoplay muted loop playsinline aria-label="Woman spinning her ring while holding a cup of tea"></video><div class="txt"><div class="box">
    <p class="eyebrow">Mix &amp; match any rings</p>
    <h1>Spin away<br>the stress.</h1>
    ${tiers()}
    <p class="sub">On every ring in the store. The free pieces come off automatically in your cart.</p>
    <a class="btn pill" href="#shop-all">Choose your rings &rarr;</a>
  </div></div></section>
  <section class="sec"><div class="wrap"><div class="grid">${best.map(card).join('')}</div></div></section>
  <section class="colband"><div class="wrap"><div class="sec-h center"><p class="kick">Find your spin</p><h2>Shop by collection</h2></div>${tiles()}</div></section>
  <section class="neckban"><div class="nb-img"><img src="img/neck.jpg" alt="Woman wearing the sunflower spinner necklace"></div><div class="nb-txt">
    <p class="kick">New · Spin necklaces</p>
    <h2>A little calm,<br>worn close.</h2>
    <p>A pendant that turns between your fingers whenever you need a pause. Mix it with your rings in any bundle.</p>
    <a class="btn" href="#collection-necklaces">Shop necklaces</a>
  </div></section>
  <section class="sec"><div class="wrap"><div class="sec-h"><h2>Spin necklaces</h2><a href="#collection-necklaces">View all</a></div><div class="grid g5">${necks.map(card).join('')}</div></div></section>
  ${reviews()}`;
}
const CREW = [13,3,14,15,4,16,17,7,18,19,20,12,21,22,23,24,25,26];
const reviews = () => `<section class="crew"><div class="wrap">
  <div class="crew-h"><div><span class="kick">Real hands, real calm</span><h2>The Twirl Club</h2></div>
</div>
  </div><div class="crew-track"><div class="crew-move">${[...CREW,...CREW].map(n=>`<figure><img src="img/ugc${n}.jpg" alt="Our rings worn day to day" decoding="async"></figure>`).join('')}</div></div><div class="wrap">
  </div></section>`;

let tab = 'all', sort = 'featured';
function listing(kind) {
  let list, head;
  if (kind === 'best') { list = P.filter(p => p.best); head = banner('img/bn-best.jpg','Best sellers','The pieces our customers come back for.'); }
  else if (kind === 'new') { list = P.slice().sort((a,b)=>(b.fresh|0)-(a.fresh|0)); head = banner('img/bn-new.jpg','New arrivals','Every piece, newest first.','60% 50%'); }
  else if (kind.startsWith('col-')) { const c = COLS.find(x => 'col-' + x.id === kind); if (!c) return home(); list = inCol(c.id); head = banner(c.img, c.name, c.text, '50% 40%'); }
  else { list = P.slice(); head = banner('img/bn-coll.jpg','Shop all','Every piece we make. Mix any 3 or 5 for the bundle price.'); }
  const showTabs = !kind.startsWith('col-');
  let shown = tab === 'all' || !showTabs ? list : list.filter(p => p.c === tab);
  if (sort === 'az') shown = shown.slice().sort((a,b) => a.n.localeCompare(b.n));
  const tabsL = [['all','All'], ...COLS.map(c => [c.id, c.name])].filter(([id]) => id === 'all' || list.some(p => p.c === id));
  return `${head}<div class="wrap">
   ${showTabs ? `<div class="tabs" role="tablist">${tabsL.map(([id,t]) => `<button data-tab="${id}" class="${tab===id?'on':''}">${esc(t)}</button>`).join('')}</div>` : '<div style="height:30px"></div>'}
   <div class="bar"><span>${shown.length} ${shown.length===1?'piece':'pieces'}</span><select id="sort" aria-label="Sort"><option value="featured">Featured</option><option value="az">A to Z</option></select></div>
   <div class="grid">${shown.map(card).join('') || '<p>Nothing here yet.</p>'}</div></div><div style="height:64px"></div>`;
}
function collections() {
  return `${banner('img/bn-coll.jpg','Collections','Find the spin that fits you.')}<section class="sec"><div class="wrap">${tiles()}</div></section>`;
}

let gi = 0, tier = 3, slots = [], pickFor = -1, pickTab = 'all';
const ico = {
  ship:'<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M3 7h11v9H3zM14 10h4l3 3v3h-7"/><circle cx="7" cy="17" r="1.6"/><circle cx="17" cy="17" r="1.6"/></svg>',
  ret:'<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M4 12a8 8 0 1 0 3-6.2"/><path d="M4 4v4h4"/></svg>',
  fit:'<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="12" cy="12" r="7"/><circle cx="12" cy="12" r="4"/></svg>',
  lock:'<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/></svg>'
};
const slotLabels = n => n === 3 ? ['Choose your 2nd piece','Choose your FREE piece'] : n === 5 ? ['Choose your 2nd piece','Choose your 3rd piece','Choose a FREE piece','Choose a FREE piece'] : [];
function offerBox(p) {
  const opt = (n, title, badge, price, was) => {
    const on = tier === n, labels = slotLabels(n);
    const body = on && n > 1 ? `<div class="slots">
      <div class="slot fill"><img src="img/${p.k}.jpg" alt=""><span>${esc(p.n)}</span><em>This piece</em></div>
      ${labels.map((l,k) => { const q = slots[k] && byH(slots[k]); return q
        ? `<button class="slot fill" data-slot="${k}"><img src="img/${q.k}.jpg" alt=""><span>${esc(q.n)}</span><em>${l.includes('FREE')?'Free':'Change'}</em></button>`
        : `<button class="slot" data-slot="${k}"><b>+</b><span>${l}</span></button>`; }).join('')}
    </div>` : '';
    return `<div class="bo ${on?'on':''}"><button class="bo-h" data-tier="${n}"><span class="dot"></span><span class="t"><b>${title}</b>${badge?`<i>${badge}</i>`:''}</span><span class="p">${money(price)}${was?`<s>${money(was)}</s>`:''}</span></button>${body}</div>`;
  };
  return `<div class="mix"><span>Mix any pieces you want</span></div>
  <div class="bundles">
    ${opt(3,'Buy 2, get 1 free', money((2*pr(p)+T3-2*PRICE)/3)+' each', 2*pr(p)+T3-2*PRICE, 3*pr(p))}
    ${opt(5,'Buy 3, get 2 free', 'Save '+money(2*pr(p)+OFF5), 3*pr(p)-OFF5, 5*pr(p))}
    ${opt(1,'Buy 1', '', pr(p), 0)}
  </div>
  <p class="note">Free pieces are discounted automatically in the cart.</p>`;
}
function addLabel() {
  const p = byH(location.hash.slice(9));
  if (tier === 1) return `Add to cart · ${money(pr(p))}`;
  const need = slotLabels(tier).length - slots.filter(Boolean).length;
  const units = [p, ...slots.slice(0, slotLabels(tier).length).map(byH)].filter(Boolean).map(q => ({h:q.h, v:pr(q)}));
  return need > 0 ? `Choose ${need} more ${need===1?'piece':'pieces'}` : `Add ${tier} pieces to cart · ${money(price(units).total)}`;
}
function product(h) {
  const p = byH(h); if (!p) return home();
  const g = imgs(p), col = COLS.find(c => c.id === p.c);
  const also = P.filter(x => x.h !== p.h && x.c === p.c).slice(0, 8);
  const seen = recent().filter(x => x !== p.h).map(byH).filter(Boolean).slice(0, 8);
  return `<div class="wrap"><div class="crumbs"><a href="#home">Home</a> / <a href="#collection-${col.id}">${esc(col.name)}</a> / ${esc(p.n)}</div>
  <div class="pdp">
    <div class="gal"><div class="thumbs">${g.map((s,k)=>`<button data-g="${k}" class="${k===gi?'on':''}" aria-label="Photo ${k+1}"><img src="${s}" alt=""></button>`).join('')}</div><div class="main"><img id="mainImg" src="${g[gi]}" alt="${esc(p.n)}"></div></div>
    <div class="info">
      <span class="tp"><b>★★★★★</b> 5,000+ reviews on Trustpilot</span>
      <h1>${esc(p.n)}</h1>
      <div class="price">${money(pr(p))}</div>
      <p class="sub">${esc(p.d)}</p>
      ${offerBox(p)}
      <button class="btn block" id="add">${addLabel()}</button>
      <div class="trust"><div>${ico.ship}Free tracked shipping</div><div>${ico.ret}30-day returns</div><div>${ico.fit}${p.neck?'Adjustable chain':'Adjustable size'}</div><div>${ico.lock}Secure checkout</div></div>
      <details><summary>About this piece</summary><div class="in"><p>${esc(p.d)} ${p.neck?'The pendant turns freely, so your fingers always have something to do.':'The outer part turns freely around the band, so your fingers always have something to do.'}</p><p><b>Details</b></p><ul><li>Design: ${esc(p.n)}</li><li>Material: stainless steel, ${esc(p.m.toLowerCase())} finish</li><li>Fit: ${p.neck?'adjustable chain':'adjustable'}</li></ul></div></details>
      <details><summary>Care</summary><div class="in">Wipe with a soft dry cloth. Take it off before swimming in chlorine or the sea, and keep it away from perfume and lotions to keep the shine.</div></details>
      <details><summary>How buy 2, get 1 free works</summary><div class="in"><ol><li>Pick a bundle: 3 pieces or 5 pieces.</li><li>Choose any pieces you like, styles can be mixed.</li><li>Add them to the cart. The free pieces are applied automatically, no code needed.</li></ol></div></details>
      <details><summary>Shipping &amp; returns</summary><div class="in"><ul><li>Free tracked shipping on every order.</li><li>Ships in 1 to 3 business days, arrives in 5 to 9.</li><li>30 days to return or exchange.</li><li>Arrived damaged? We replace or refund it.</li></ul></div></details>
    </div>
  </div></div>
  ${reviews()}
  <section class="sec"><div class="wrap"><div class="sec-h"><h2>You may also like</h2></div><div class="rail">${also.map(card).join('')}</div></div></section>
  ${seen.length ? `<section class="sec" style="padding-top:0"><div class="wrap"><div class="sec-h"><h2>Recently viewed</h2></div><div class="rail">${seen.map(card).join('')}</div></div></section>` : ''}
  <div class="picker" id="picker" hidden></div>`;
}
function drawPicker() {
  const el = document.getElementById('picker'); if (!el) return;
  if (pickFor < 0) { el.hidden = true; return; }
  const label = slotLabels(tier)[pickFor] || 'Choose a piece';
  const list = pickTab === 'all' ? P : inCol(pickTab);
  el.hidden = false;
  el.innerHTML = `<div class="pk" role="dialog" aria-label="${esc(label)}"><div class="pk-h"><h3>${esc(label)}</h3><button id="pkClose" aria-label="Close">×</button></div>
   <div class="pills">${[['all','All'],...COLS.map(c=>[c.id,c.name])].map(([id,t])=>`<button data-ptab="${id}" class="${pickTab===id?'on':''}">${esc(t)}</button>`).join('')}</div>
   <div class="pk-g">${list.map(q=>`<button data-pick="${q.h}"><img src="img/${q.k}.jpg" alt="" loading="lazy"><span>${esc(q.n)}</span></button>`).join('')}</div></div>`;
}
function help() {
  return `<div class="wrap" style="max-width:760px;padding:48px 20px"><h1 style="font-size:40px;margin:0 0 20px">Help</h1>
  <details open><summary>Shipping &amp; delivery</summary><div class="in">Free tracked shipping on every order. Ships in 1 to 3 business days, arrives in 5 to 9.</div></details>
  <details><summary>Returns &amp; exchanges</summary><div class="in">You have 30 days from delivery to return or exchange.</div></details>
  <details><summary>Ring size guide</summary><div class="in">Most of our rings are adjustable. For fixed sizes, measure the inside diameter of a ring you already wear: 16.5 mm is size 6, 17.3 mm size 7, 18.1 mm size 8, 19 mm size 9.</div></details>
  <details><summary>Track your order</summary><div class="in">You get a tracking link by email as soon as your order ships.</div></details></div>`;
}

/* ---------- recent ---------- */
function recent() { try { return JSON.parse(localStorage.getItem('tw_recent') || '[]'); } catch { return []; } }
function pushRecent(h) { try { const r = [h, ...recent().filter(x => x !== h)].slice(0, 10); localStorage.setItem('tw_recent', JSON.stringify(r)); } catch {} }

/* ---------- cart ---------- */
let cart = [];
try { cart = JSON.parse(localStorage.getItem('tw_cart') || '[]').filter(x => byH(x.h)); } catch {}
const save = () => { try { localStorage.setItem('tw_cart', JSON.stringify(cart)); } catch {} };
const qty = () => cart.reduce((s, x) => s + x.q, 0);
function totals() {
  const units = []; cart.forEach(x => { const p = byH(x.h); for (let k = 0; k < x.q; k++) units.push({h:x.h, v:pr(p)}); });
  const r = price(units);
  return {n: units.length, total: r.total, full: r.full, free: r.free.length, freeList: r.free};
}
function addOne(h, q) { const it = cart.find(x => x.h === h); if (it) it.q += q; else cart.push({h, q}); }
function add(h, q) { addOne(h, q); save(); drawCart(); openCart(); }
function drawCart() {
  const t = totals(), d = document.getElementById('drawer'), c = document.getElementById('count');
  c.hidden = !t.n; c.textContent = t.n;
  const next = t.n % 5 < 3 ? 3 - t.n % 5 : 5 - t.n % 5;
  const msg = !t.n ? 'Add 3 rings and 1 is free' : (t.n % 5 === 0 ? 'You unlocked 2 free rings!' : (t.n % 5 < 3 ? `Add ${next} more and get 1 ring free` : `Add ${next} more and get 2 rings free`));
  const pct = Math.min(100, ((t.n % 5 || (t.n ? 5 : 0)) / 5) * 100);
  // mark free units: the last free-count units are free (all same price)
  const fl = t.freeList || [];
  const rows = cart.map((x, k) => { const p = byH(x.h); const f = Math.min(x.q, fl.filter(h => h === x.h).length); const paid = x.q - f; const PRICE = pr(p);
    return `<div class="it"><img src="img/${p.k}.jpg" alt=""><div><b>${esc(p.n)}</b><small>${esc(p.m)}</small><br><div class="qty"><button data-dec="${k}" aria-label="Less">−</button><span>${x.q}</span><button data-inc="${k}" aria-label="More">+</button></div></div>
    <div class="p">${f ? `<span class="free">${f} free</span><s>${money(x.q*PRICE)}</s>${money(paid*PRICE)}` : money(x.q*PRICE)}</div></div>`; }).join('');
  const ups = P.filter(p => !cart.some(x => x.h === p.h) && p.best).slice(0, 4);
  d.innerHTML = `<div class="dh"><h3>Your cart (${t.n})</h3><button id="closeCart" aria-label="Close">×</button></div>
   <div class="prog"><p>${msg}</p><div class="track"><i style="width:${pct}%"></i></div><div class="steps"><span>1 ring</span><span>3 rings · 1 free</span><span>5 rings · 2 free</span></div></div>
   <div class="items">${rows || '<div class="empty">Your cart is empty.<br><br><a class="btn" href="#best-sellers">Shop best sellers</a></div>'}</div>
   ${t.n ? `<div class="up"><h4>Complete your stack</h4><div class="row">${ups.map(p=>`<div class="mini"><img src="img/${p.k}.jpg" alt=""><span>${esc(p.n)}<br><b>${money(pr(p))}</b></span><button data-up="${p.h}">+ Add</button></div>`).join('')}</div></div>
   <div class="df">${t.free ? `<div class="ln"><span>Bundle savings</span><span class="save">−${money(t.full - t.total)}</span></div>` : ''}<div class="ln"><span>Shipping</span><span>Free</span></div><div class="ln tot"><span>Total</span><span>${money(t.total)}</span></div><button class="btn block" id="checkout">Checkout</button><small>Secure checkout · Free tracked shipping · 30-day returns</small></div>` : ''}`;
}
const root = document.documentElement;
function openCart() { root.classList.add('open'); }
function closeAll() { root.classList.remove('open', 'mopen'); }
let tt; function toast(m) { const e = document.getElementById('toast'); e.textContent = m; e.classList.add('show'); clearTimeout(tt); tt = setTimeout(() => e.classList.remove('show'), 2600); }

/* ---------- router ---------- */
function route() {
  const h = (location.hash || '#home').slice(1), app = document.getElementById('app');
  closeAll();
  let html;
  if (h.startsWith('product-')) { const ph = h.slice(8); if (byH(ph)) pushRecent(ph); html = product(ph); }
  else if (h === 'best-sellers') html = listing('best');
  else if (h === 'new-arrivals') html = listing('new');
  else if (h === 'shop-all') html = listing('all');
  else if (h === 'collections') html = collections();
  else if (h.startsWith('collection-')) html = listing('col-' + h.slice(11));
  else if (h === 'help') html = help();
  else html = home();
  app.innerHTML = html;
  const s = document.getElementById('sort'); if (s) s.value = sort;
  document.querySelectorAll('.nav a').forEach(a => a.classList.toggle('on', a.getAttribute('href') === '#' + h));
  window.scrollTo(0, 0);
}
let cur = '';
addEventListener('hashchange', () => { const h = location.hash; if (h !== cur) { gi = 0; slots = []; tier = 3; pickFor = -1; } if (!/^#(best-sellers|new-arrivals|shop-all)$/.test(h)) tab = 'all'; cur = h; route(); });

/* ---------- events ---------- */
const reDraw = () => { const y = scrollY; route(); scrollTo(0, y); };
document.addEventListener('click', e => {
  const qa = e.target.closest('[data-qa]'); if (qa) { e.preventDefault(); e.stopPropagation(); add(qa.dataset.qa, 1); return; }
  const t = e.target.closest('button,[data-tab]'); if (!t) { if (e.target.id === 'scrim') closeAll(); if (e.target.id === 'picker') { pickFor = -1; drawPicker(); } return; }
  const ph = location.hash.slice(9);
  if (t.dataset.tab) { tab = t.dataset.tab; reDraw(); }
  else if (t.dataset.g) { gi = +t.dataset.g; document.getElementById('mainImg').src = imgs(byH(ph))[gi]; document.querySelectorAll('.thumbs button').forEach((b,k)=>b.classList.toggle('on',k===gi)); }
  else if (t.dataset.tier) { const n = +t.dataset.tier; if (n !== tier) { tier = n; slots = []; } reDraw(); }
  else if (t.dataset.slot) { pickFor = +t.dataset.slot; pickTab = 'all'; drawPicker(); }
  else if (t.dataset.ptab) { pickTab = t.dataset.ptab; drawPicker(); }
  else if (t.dataset.pick) { slots[pickFor] = t.dataset.pick; pickFor = -1; reDraw(); }
  else if (t.id === 'pkClose') { pickFor = -1; drawPicker(); }
  else if (t.id === 'add') {
    if (tier === 1) { add(ph, 1); return; }
    const need = slotLabels(tier).length;
    const first = slots.findIndex((x, k) => k < need && !x);
    if (slots.filter(Boolean).length < need) { pickFor = first < 0 ? 0 : first; pickTab = 'all'; drawPicker(); return; }
    addOne(ph, 1); slots.slice(0, need).forEach(h => addOne(h, 1)); slots = []; save(); reDraw(); drawCart(); openCart();
  }
  else if (t.dataset.inc) { cart[+t.dataset.inc].q++; save(); drawCart(); }
  else if (t.dataset.dec) { const k = +t.dataset.dec; if (--cart[k].q <= 0) cart.splice(k, 1); save(); drawCart(); }
  else if (t.dataset.up) { add(t.dataset.up, 1); }
  else if (t.id === 'cartBtn') { drawCart(); openCart(); }
  else if (t.id === 'closeCart' || t.id === 'mclose') closeAll();
  else if (t.id === 'burger') root.classList.add('mopen');
  else if (t.id === 'checkout') toast('Checkout opens when the store is live on Shopify.');
});
document.getElementById('scrim').addEventListener('click', closeAll);
document.addEventListener('change', e => { if (e.target.id === 'sort') { sort = e.target.value; const y = scrollY; route(); scrollTo(0, y); } });
document.addEventListener('keydown', e => { if (e.key === 'Escape') { closeAll(); pickFor = -1; drawPicker(); } });
document.getElementById('newsForm').addEventListener('submit', e => { e.preventDefault(); document.getElementById('newsMsg').textContent = 'Thanks! Sign-ups connect once the store is live.'; });
addEventListener('claude:export', e => e.detail.setRows && e.detail.setRows('#app', P.map(p => ({Ring: p.n, Metal: p.m, Collection: (COLS.find(c=>c.id===p.c)||{}).name, Price: money(pr(p))}))));

document.getElementById('topmarq').innerHTML = marquee();
cur = location.hash; drawCart(); route();
}
// preload crew photos so the strip never shows empty frames
CREW.forEach(n => { const i = new Image(); i.src = `img/ugc${n}.jpg`; });
