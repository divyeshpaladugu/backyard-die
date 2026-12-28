// Everything the screens show. Names, prices and levels are samples from the money and cards plans.
const GUYS = { mullet: 'Mullet', bearded: 'Red Beard', blond: 'Blondie', 'backwards-hat': 'Shades' };
const OUTFITS = { classic: { n: 'Classic', own: 1 }, luau: { n: 'Luau', own: 1 }, picnic: { n: 'Picnic', coins: 2500 }, rugby: { n: 'Rugby', coins: 4000 }, tiedye: { n: 'Tie-dye', gold: 500 } };
const HATS = { '': { n: 'Their own', own: 1 }, bucket: { n: 'Bucket', own: 1 }, straw: { n: 'Straw', coins: 1500 }, cowboy: { n: 'Cowboy', gold: 100 } };
const SHADES = { '': { n: 'Their own', own: 1 }, wrap: { n: 'Wraparounds', coins: 1500 } };
const DICE = { white: { n: 'Classic', own: 1 }, red: { n: 'Red', own: 1 }, wood: { n: 'Wood', coins: 1500 }, camo: { n: 'Camo', coins: 2500 }, melon: { n: 'Watermelon', gold: 100 }, disco: { n: 'Disco', gold: 100 } };
const svg = (w, h, s) => `url("data:image/svg+xml,${encodeURIComponent(`<svg xmlns='http://www.w3.org/2000/svg' width='${w}' height='${h}' viewBox='0 0 ${w} ${h}'>${s}</svg>`)}")`;
const flower = (x, y, c, r = 5) => [0, 72, 144, 216, 288].map(a => `<circle cx='${x + r * Math.sin(a / 57.3)}' cy='${y - r * Math.cos(a / 57.3)}' r='${r * .72}' fill='${c}'/>`).join('') + `<circle cx='${x}' cy='${y}' r='${r * .5}' fill='#ffb32e'/>`;
const BANNERS = {
  picnic: { n: 'Picnic', own: 1, p: 'conic-gradient(#d8321f 25%,#ee9a8a 0 50%,#fff6e4 0 75%,#ee9a8a 0)', s: '16px 16px' },
  chair: { n: 'Lawn chair', own: 1, p: 'repeating-linear-gradient(0deg,#0000 0 9px,#3f8f5fcc 9px 14px,#0000 14px 18px,#ffb32ecc 18px 21px),repeating-linear-gradient(90deg,#fff6e4 0 9px,#3f8f5f 9px 14px,#fff6e4 14px 18px,#ffb32e 18px 21px)' },
  luau: { n: 'Luau', coins: 1500, p: svg(44, 44, `<rect width='44' height='44' fill='#0f8f8a'/>${flower(11, 12, '#fff1d6')}${flower(33, 33, '#ff7d62')}`) },
  camo: { n: 'Camo', coins: 1500, p: svg(80, 44, `<rect width='80' height='44' fill='#8a8a5c'/><path d='M0 8q14-10 26 0t20 2-8 12-24 2-14-8zM50 30q10-9 22-2t8 14H52z' fill='#4d5533'/><path d='M28 26q12-6 18 2t-6 12-18-2zM56 0h20q0 10-10 12T56 0z' fill='#6b4f33'/><path d='M4 34q8-6 14 0t-4 10H0zM40 8q8-2 10 4t-8 5z' fill='#b7ae86'/>`) },
  sunset: { n: 'Sunset', coins: 2500, p: 'linear-gradient(#3b2a63 0 20%,#8c3b6e 0 40%,#d9503f 0 60%,#f58a2c 0 80%,#ffc93c 0)' },
  lights: { n: 'String lights', gold: 100, p: svg(66, 44, `<rect width='66' height='44' fill='#16294a'/><path d='M0 9q33 20 66 0' stroke='#0a1220' stroke-width='2' fill='none'/>${[[11, 17], [33, 23], [55, 17]].map(([x, y]) => `<circle cx='${x}' cy='${y}' r='9' fill='#ffd76b' opacity='.28'/><circle cx='${x}' cy='${y}' r='4.5' fill='#ffe9a8'/>`).join('')}`) },
  race: { n: 'Checkered', gold: 100, p: 'conic-gradient(#fff 25%,#222 0 50%,#fff 0 75%,#222 0)', s: '15px 15px' },
  gold: { n: 'Gold Dice', gold: 1000, p: svg(44, 44, `<rect width='44' height='44' fill='#d08c12'/>${[[2, 4], [24, 22]].map(([x, y]) => `<rect x='${x}' y='${y}' width='18' height='18' rx='4' fill='#ffd24a'/><g fill='#7a4300'><circle cx='${x + 5}' cy='${y + 5}' r='2'/><circle cx='${x + 9}' cy='${y + 9}' r='2'/><circle cx='${x + 13}' cy='${y + 13}' r='2'/></g>`).join('')}`) },
};
const T = '#cf3a1c', D = '#1c7f9c';
const CARDS = {
  fireball: { n: 'Fireball', slot: 'toss', lv: 4, have: 26, d: 'Your toss leaves the table about twice as fast.', a: 'They can back up early, or use Slow-mo.' },
  pots: { n: 'Big pots', slot: 'toss', lv: 3, have: 23, d: 'Their cups turn into big kitchen pots for one toss.', a: 'They can guard the rebounds, or use Lids.' },
  slowmo: { n: 'Slow-mo', slot: 'def', lv: 3, have: 14, d: 'Time slows after the bounce, and you run faster.', a: 'They can aim for a cup, since a sink can’t be caught.' },
  hands: { n: 'Big hands', slot: 'def', lv: 2, have: 11, d: 'Your hands grow and catch from further away.', a: 'They can toss away from both of your guys.' },
  drop: { n: 'Drop shot', slot: 'toss', lv: 0, at: 8, d: 'Lands soft and barely rolls off the edge.', a: 'They can step in close.' },
  ghost: { n: 'Ghost die', slot: 'toss', lv: 0, at: 12, d: 'Fades out at the top and comes back at the bounce.', a: 'They can follow its shadow on the table.' },
  lids: { n: 'Lids', slot: 'def', lv: 0, at: 10, d: 'Your cups are covered for one toss.', a: 'They can aim for open table.' },
  second: { n: 'Second chance', slot: 'def', lv: 0, at: 14, d: 'Your first miss pops back up once.', a: 'They can make you run, so the second try is hard too.' },
};
const NEED = [0, 0, 5, 10, 20, 40, 60, 90, 120], COST = [0, 0, 100, 200, 300, 500, 800, 1200, 1900]; // to reach that level
const PACKS = [[100, '$0.99', 'pack1'], [500, '$4.99', 'pack2'], [1050, '$9.99', 'pack3'], [2200, '$19.99', 'pack4']];
const SW = [[100, 2000], [500, 10000]];
const sc = (sky, s) => `<svg viewBox="0 0 390 92" preserveAspectRatio="xMidYMid slice"><rect width="390" height="92" fill="${sky}"/>${s}</svg>`;
const ARENAS = [
  { n: 'Backyard', at: 0, art: '<img src="img/yard.jpg" alt="">' },
  { n: 'Frat House', at: 300, art: sc('#9fd0ee', `<path d="M0 70h390v22H0z" fill="#79a34c"/><path d="M95 24h200v50H95z" fill="#b5583e"/><path d="M85 26 195 2l110 24z" fill="#fff6e4"/><path d="M85 24h220v6H85zM88 70h214v6H88z" fill="#e9dcc0"/>${[100, 143, 186, 229, 280].map(x => `<path d="M${x} 30h10v42h-10z" fill="#fffaf0"/>`).join('')}<path d="M205 46h16v26h-16z" fill="#2f4a3c"/><path d="M20 62h50v14H20z" fill="#8a6a3c"/><path d="M16 56h8v20h-8zM66 56h8v20h-8z" fill="#745630"/><circle cx="350" cy="34" r="34" fill="#3f6b38"/>`) },
  { n: 'Tailgate', at: 700, art: sc('#f7d9a8', `<path d="M60 30q135-34 270 0v34H60z" fill="#c9b49a"/><path d="M60 40h270v5H60zM60 52h270v5H60z" fill="#ad967b"/><path d="M0 64h390v28H0z" fill="#93a04e"/><path d="M20 44 60 24l40 20zM26 44h4v28h-4zM90 44h4v28h-4z" fill="#fff6e4"/><path d="M225 52h50l12-16h34l8 16h12v18H225z" fill="#c4471f"/><path d="M291 40h14v12h-20zM309 40h9l6 12h-15z" fill="#dff0f6"/><circle cx="250" cy="72" r="9" fill="#2b1a12"/><circle cx="318" cy="72" r="9" fill="#2b1a12"/><circle cx="370" cy="42" r="26" fill="#e0802a"/>`) },
  { n: 'Beach', at: 1200, art: sc('#ffb199', `<circle cx="150" cy="44" r="22" fill="#fff0b8"/><path d="M0 44h390v26H0z" fill="#2fa9a8"/><path d="M0 66q60-8 120 0t130 0 140 0v26H0z" fill="#f3dcae"/><path d="M235 40h155v5H235zM250 45h4v14h-4zM290 45h4v14h-4zM330 45h4v14h-4zM370 45h4v14h-4z" fill="#7a5230"/><path d="M40 30h40v22H40zM36 26l24-12 24 12z" fill="#fff6e4"/><path d="M42 52 34 80M78 52l8 28" stroke="#fff6e4" stroke-width="4"/>`) },
  { n: 'Rooftop', at: 1800, art: sc('#142447', `<path d="M0 40h30V22h36v26h22V30h40v18h30V12h34v36h26V26h44v20h28V18h36v30h30V34h34v58H0z" fill="#24396b"/>${Array.from({ length: 34 }, (_, i) => `<path d="M${(i * 53) % 385} ${36 + (i * 17) % 30}h4v5h-4z" fill="#ffd76b"/>`).join('')}<path d="M0 72h390v20H0z" fill="#8b4a34"/><path d="M0 14q98 30 195 6t195-6" stroke="#0a1220" stroke-width="2" fill="none"/>${[20, 70, 120, 170, 220, 270, 320, 370].map((x, i) => `<circle cx="${x}" cy="${[21, 26, 28, 25, 18, 14, 13, 15][i]}" r="4" fill="#ffe9a8"/>`).join('')}`) },
];
