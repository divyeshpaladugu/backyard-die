// Everything the screens show. Names, prices and levels are samples from the money and cards plans.
const GUYS = { mullet: 'Mullet', bearded: 'Red Beard', blond: 'Blondie', 'backwards-hat': 'Shades' };
const OUTFITS = { classic: { n: 'Classic', own: 1 }, luau: { n: 'Luau', own: 1 }, picnic: { n: 'Picnic', coins: 2500 }, rugby: { n: 'Rugby', coins: 4000 }, tiedye: { n: 'Tie-dye', gold: 500 } };
const HATS = { '': { n: 'Their own', own: 1 }, bucket: { n: 'Bucket', own: 1 }, straw: { n: 'Straw', coins: 1500 }, cowboy: { n: 'Cowboy', gold: 100 } };
const SHADES = { '': { n: 'Their own', own: 1 }, wrap: { n: 'Wraparounds', coins: 1500 } };
const DICE = { white: { n: 'Classic', own: 1 }, red: { n: 'Red', own: 1 }, wood: { n: 'Wood', coins: 1500 }, camo: { n: 'Camo', coins: 2500 }, melon: { n: 'Watermelon', gold: 100 }, disco: { n: 'Disco', gold: 100 } };
const EMOTES = { sprinkler: { n: 'Sprinkler', gold: 200 }, mower: { n: 'Lawnmower', gold: 200 } };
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
  gold: { n: 'High roller', gold: 1000, p: svg(44, 44, `<rect width='44' height='44' fill='#d08c12'/>${[[2, 4], [24, 22]].map(([x, y]) => `<rect x='${x}' y='${y}' width='18' height='18' rx='4' fill='#ffd24a'/><g fill='#7a4300'><circle cx='${x + 5}' cy='${y + 5}' r='2'/><circle cx='${x + 9}' cy='${y + 9}' r='2'/><circle cx='${x + 13}' cy='${y + 13}' r='2'/></g>`).join('')}`) },
};
const T = '#e02a1a', D = '#1f5bff';
const CARDS = {
  fireball: { n: 'Fireball', slot: 'toss', cost: 4, lv: 6, have: 31, d: 'Comes off the table twice as fast.', a: 'They can back up early, or use Slow-mo.' },
  pots: { n: 'Pots', slot: 'toss', cost: 5, lv: 3, have: 23, d: 'Their cups turn into big kitchen pots.', a: 'They can guard the rebounds, or use Lids.' },
  drop: { n: 'Drop shot', slot: 'toss', cost: 3, lv: 2, have: 4, at: 2, d: 'Lands soft and dribbles off the closest edge.', a: 'They can step in close.' },
  ghost: { n: 'Ghost die', slot: 'toss', cost: 3, lv: 0, at: 6, d: 'Disappears at the top and comes back after the bounce.', a: 'They can follow its shadow.' },
  zigzag: { n: 'Zigzag', slot: 'toss', cost: 4, lv: 1, have: 2, at: 4, d: 'Swerves side to side after the bounce.', a: 'They can wait for the last swerve.' },
  slowmo: { n: 'Slow-mo', slot: 'def', cost: 4, lv: 4, have: 9, d: 'Time slows down when the die bounces.', a: 'They can aim for a cup, since a sink can’t be caught.' },
  hands: { n: 'Foam hands', slot: 'def', cost: 4, lv: 8, have: 0, d: 'Giant foam fingers that catch from further away.', a: 'They can toss away from both of your guys.' },
  dive: { n: 'Super dive', slot: 'def', cost: 3, lv: 5, have: 33, at: 5, d: 'Dive twice as far, with a surer grab.', a: 'They can toss right at you.' },
  tramp: { n: 'Trampoline', slot: 'def', cost: 3, lv: 7, have: 52, at: 3, d: 'The first drop bounces back up for a second try.', a: 'They can make you run, so the second try is hard too.' },
  lids: { n: 'Lids', slot: 'def', cost: 5, lv: 0, at: 7, d: 'Covers your cups, so nothing can sink.', a: 'They can aim for open table.' },
};
const NEED = [0, 0, 5, 10, 20, 40, 60, 90, 120], COST = [0, 0, 100, 200, 300, 500, 800, 1200, 1900]; // to reach that level
const PACKS = [[100, '$0.99', 'pack1'], [500, '$4.99', 'pack2'], [1050, '$9.99', 'pack3'], [2200, '$19.99', 'pack4']];
const SW = [[100, 2000], [500, 10000]];
const ARENAS = [['Backyard', 0], ['Frat House', 300], ['Tailgate', 700], ['Beach', 1200], ['Rooftop', 1800]].map(([n, at]) => ({ n, at, img: 'img/a-' + n.toLowerCase().replace(' ', '-') + '.jpg', x: { Backyard: 62, 'Frat House': 40, Tailgate: 60, Beach: 45, Rooftop: 55 }[n] }));
// The choices behind the Options tab.
const COINS = { coin_stack: 'Stack', coin_stackcup: 'Stack, cup on top', coin_cup: 'One coin' };
// earned in matches, then mostly bought. An empty earned picture means whichever yellow coin is picked.
const MONEY = [
  ['Coins', '', 'Diamond Dice', 'diamond_die'], ['Coins', '', 'Diamonds', 'diamond'], ['Coins', '', 'Ice Dice', 'ice'], ['Coins', '', 'Emeralds', 'emerald'], ['Coins', '', 'Clovers', 'clover'],
  ['Coins', '', 'Fireflies', 'fireflies'], ['Coins', '', 'Marbles', 'marble'], ['Tickets', 'blue_ticket', 'Gold Dice', 'gold_die'], ['Lids', 'blue_lid', 'Gold Dice', 'gold_die'], ['Stickers', 'mint_sticker', 'Gold Dice', 'gold_die'],
];
// What each card does at a level, from the cards plan: [words, at level 1, at level 8, digits]. The others have no numbers yet.
const GROW = { fireball: ['Speed', 2.1, 2.15, 2, '× a normal toss'], pots: ['Pot size', 1.65, 2, 2, '× a cup'], slowmo: ['Lasts', 1.2, 2, 1, ' seconds'], hands: ['Extra reach', 0, 10, 0, '%'], dive: ['Dive', 2, 2.2, 1, '× as far'], ghost: ['Hidden', .35, .39, 2, ' seconds'] };
const MODES = {
  Ranked: { n: 'Ranked 1v1', d: 'You play both guys. Win trophies.', at: 'c-hands' }, '2v2': { n: '2v2', d: 'You and a friend, one guy each. No trophies.', at: 'face2' },
  Plain: { n: 'No power-ups', d: 'Just the die, no stickers. No trophies.', at: 'die-white' },
};
// st: on, match, lobby or off
const FRIENDS = [
  { id: 'sam', lvl: 23, name: 'Sam', ban: 'luau', tro: 612, st: 'on', team: [{ guy: 'blond', outfit: 'picnic', hat: 'straw', shades: '' }, { guy: 'backwards-hat', outfit: 'luau', hat: '', shades: '' }] },
  { id: 'jules', lvl: 8, name: 'Jules', ban: 'sunset', tro: 268, st: 'lobby', team: [{ guy: 'backwards-hat', outfit: 'rugby', hat: 'bucket', shades: '' }, { guy: 'mullet', outfit: 'tiedye', hat: '', shades: '' }] },
  { id: 'rob', lvl: 41, name: 'Big Rob', ban: 'camo', tro: 731, st: 'match', team: [{ guy: 'bearded', outfit: 'rugby', hat: 'cowboy', shades: '' }, { guy: 'blond', outfit: 'classic', hat: '', shades: '' }] },
  { id: 'nia', lvl: 34, name: 'Nia', ban: 'race', tro: 555, st: 'on', team: [{ guy: 'mullet', outfit: 'rugby', hat: '', shades: 'wrap' }, { guy: 'bearded', outfit: 'classic', hat: '', shades: '' }] },
  { id: 'duke', lvl: 14, name: 'Duke', ban: 'picnic', tro: 424, st: 'on', team: [{ guy: 'backwards-hat', outfit: 'picnic', hat: '', shades: '' }, { guy: 'bearded', outfit: 'tiedye', hat: 'bucket', shades: '' }] },
  { id: 'casey', lvl: 6, name: 'Casey', ban: 'chair', tro: 190, st: 'off', ago: '2 h ago', team: [{ guy: 'blond', outfit: 'luau', hat: '', shades: '' }, { guy: 'mullet', outfit: 'classic', hat: '', shades: '' }] },
];
const RECENT = [{ id: 'tuck', name: 'Tuck', lvl: 12, tro: 301, how: 'You won 11 to 8' }, { id: 'ray', name: 'Ray', lvl: 8, tro: 255, how: 'You lost 9 to 11' }];
// takes on one page: the poster, tape to play, cards up top. Each has the boards it was drawn for.
const TAKES = { 1: ['Cleaned up', 'red'], 2: ['Red tape', 'blue'], 3: ['Long strip', 'red'], 4: ['Taped up', 'red'], 5: ['Two strips', 'red'], 6: ['Huge play', 'blue'] };
const HUDS = { 1: 'Slim banners', 2: 'Just words', 3: 'Corner', 4: 'One strip' };
const SHOPS = { t_stall: 'Stand', t_tag: 'Price tag', t_bag: 'Bag' };
// Houses, from the agreed plan. People, names and scores are made up.
const HOUSE = { name: 'Porch Kings', ban: 'chair', max: 30, about: 'Play nice. Show up on Saturdays.' };
// st: on, match or off. w: war matches played today. team: their two guys as they are in their Locker now, the left one first; ban: their banner
const MATES = [
  { id: 'sam', lvl: 23, g: 24, name: 'Sam', role: 'Leader', tro: 612, st: 'on', w: 3, ban: 'luau', team: [{ guy: 'blond', outfit: 'rugby', hat: 'cowboy', shades: '' }, { guy: 'bearded', outfit: 'flannel', hat: '', shades: '' }] }, { id: 'nia', lvl: 34, g: 41, name: 'Nia', role: 'Officer', tro: 555, st: 'on', w: 2, ban: 'sunset', team: [{ guy: 'mullet', outfit: 'tiedye', hat: '', shades: 'wrap' }, { guy: 'blond', outfit: 'luau', hat: 'straw', shades: '' }] }, { id: 'rob', lvl: 41, g: 12, name: 'Big Rob', role: 'Officer', tro: 731, st: 'match', w: 1, ban: 'camo', team: [{ guy: 'bearded', outfit: 'flannel', hat: 'straw', shades: '' }, { guy: 'mullet', outfit: 'picnic', hat: '', shades: '' }] },
  { id: 'duke', lvl: 14, g: 18, name: 'Duke', role: '', tro: 424, st: 'on', w: 3, ban: 'race', team: [{ guy: 'backwards-hat', outfit: 'luau', hat: '', shades: '' }, { guy: 'bearded', outfit: 'rugby', hat: 'cowboy', shades: '' }] }, { id: 'moe', lvl: 12, g: 6, name: 'Moe', role: '', tro: 388, st: 'on', w: 0, ban: 'picnic', team: [{ guy: 'bearded', outfit: 'picnic', hat: 'sodahat', shades: 'wrap' }, { guy: 'backwards-hat', outfit: 'classic', hat: '', shades: '' }] }, { id: 'tess', g: 15, name: 'Tess', role: '', tro: 511, st: 'off', ago: '1 h ago', w: 3, ban: 'lounge', team: [{ guy: 'blond', outfit: 'flamingo', hat: '', shades: 'wrap' }, { guy: 'mullet', outfit: 'flamingo', hat: 'bucket', shades: '' }] },
  { id: 'wade', lvl: 9, g: 0, name: 'Wade', role: '', tro: 340, st: 'off', ago: '3 h ago', w: 2, ban: 'chair', team: [{ guy: 'mullet', outfit: 'classic', hat: 'bucket', shades: '' }, { guy: 'bearded', outfit: 'classic', hat: '', shades: '' }] }, { id: 'lou', lvl: 21, g: 3, name: 'Lou', role: '', tro: 477, st: 'off', ago: '5 h ago', w: 0, ban: 'lights', team: [{ guy: 'backwards-hat', outfit: 'tux', hat: 'cowboy', shades: '' }, { guy: 'blond', outfit: 'tux', hat: '', shades: '' }] }, { id: 'pike', g: 9, name: 'Pike', role: '', tro: 362, st: 'off', ago: '1 d ago', w: 0, ban: 'gold', team: [{ guy: 'bearded', outfit: 'luau', hat: '', shades: '' }, { guy: 'mullet', outfit: 'rugby', hat: 'straw', shades: '' }] },
];
// twenty more made-up people, only for the mock-up's full House
const MORE = ['Gus', 'Ivy', 'Theo', 'Remy', 'Otis', 'Jojo', 'Cal', 'Fern', 'Hank', 'Zee', 'Bo', 'Lena', 'Vic', 'Dot', 'Ray', 'Kit', 'Milo', 'June', 'Walt', 'Ada'].map((name, i) => { const T = k => ({ guy: ['mullet', 'blond', 'backwards-hat', 'bearded'][(i + k) % 4], outfit: ['luau', 'picnic', 'tiedye', 'classic', 'rugby', 'flannel'][(i * 5 + k) % 6], hat: ['', '', 'bucket', '', 'straw', '', '', 'cowboy'][(i + k * 3) % 8], shades: i % 5 ? '' : 'wrap' }); return { id: 'x' + i, name, role: '', tro: 310 + (i * 97) % 420, st: i < 5 ? 'on' : i === 5 ? 'match' : 'off', ago: `${1 + i % 9} h ago`, g: (i * 7) % 20, w: i % 4, ban: Object.keys(BANNERS)[i % 8], team: [T(0), T(1)] }; });
const OPEN = [
  { id: 'back', name: 'Back Porch', ban: 'picnic', n: 24, tro: 480, how: 'open' }, { id: 'lake', name: 'Lake House', ban: 'luau', n: 17, tro: 530, how: 'open' }, { id: 'nine', name: 'Table Nine', ban: 'race', n: 11, tro: 455, how: 'ask' }, { id: 'late', name: 'Late Checkout', ban: 'sunset', n: 28, tro: 610, how: 'ask' },
];
const CHATTER = [
  { who: 'duke', t: 'Who’s on tonight?', q: 'Who wants 2v2?' }, { who: 'nia', t: 'Me. One more war match first', q: 'I’m in' }, { who: 'moe', card: 'pots', got: 2, need: 5 }, { sys: 'Lou joined the House' }, { who: 'sam', t: 'We’re up by one cup. Everybody play your 3 today', q: 'Nice win' }, { who: 'duke', t: 'On it', q: 'Thanks!' },
];
// cups per person signed up
const RACE = [{ us: 1, name: 'Porch Kings', ban: 'chair', n: 9, c: 14.2 }, { name: 'Lake House', ban: 'luau', n: 14, c: 13.1 }, { name: 'Table Nine', ban: 'race', n: 8, c: 11.6 }, { name: 'Back Porch', ban: 'picnic', n: 21, c: 9.8 }];
const PRIZE = [[600, 20], [400], [300], [200]];
const HSTATE = { in: 'In a House', none: 'No House yet', locked: 'Before Frat House' }, WSTATE = { on: 'War on', sign: 'Sign-up days', over: 'War over' };
// The season and daily rewards, from the working plan. The season's theme and its items are samples.
const SEASON = { n: 'Pool Party', left: 23, price: '$4.99' }, STEP = 60;
OUTFITS.flamingo = { n: 'Flamingo', pass: 1 }; DICE.pool = { n: 'Pool tile', pass: 1 }; DICE.beach = { n: 'Beach ball', pass: 1 };
BANNERS.towel = { n: 'Pool towel', pass: 1, p: 'repeating-linear-gradient(90deg,#fffaf0 0 10px,#35b6e6 10px 20px,#fffaf0 20px 24px,#ffc814 24px 30px)' };
BANNERS.frat = { n: 'Frat House', pass: 1, p: '#2c5fc0' }; // from the climb
BANNERS.guest = { n: 'Guest List', pass: 1, invite: 5, p: '#43106a' }; // only from inviting five friends, never in the Shop
BANNERS.lounge = { n: 'Lounge', pass: 1, p: svg(44, 44, `<rect width='44' height='44' fill='#ff6a9b'/>${flower(11, 12, '#fff1d6')}${flower(33, 33, '#ffc814')}`) };
// c Coins, g Diamond Dice, k card copies
const DAILY = [{ c: 50 }, { k: 10 }, { c: 75 }, { g: 10 }, { c: 100 }, { k: 15 }, { c: 200, g: 15 }];
const LOOK = { shirt: { i: 'Outfit', id: 'flamingo', n: 'Flamingo shirt' }, beach: { i: 'Dice', id: 'beach', n: 'Beach ball die' }, lounge: { i: 'Banner', id: 'lounge', n: 'Lounge banner' }, pool: { i: 'Dice', id: 'pool', n: 'Pool tile die' }, towel: { i: 'Banner', id: 'towel', n: 'Towel banner' }, spr: { p: 'em-swim', n: 'Swim', s: 'Emote', see: { i: 'Emote', id: 'swim' } }, mow: { p: 'em-flamingo', n: 'Flamingo float', s: 'Emote', see: { i: 'Emote', id: 'flamingo' } }, boom: { p: 'bo-new', n: 'Secret cup explosion', s: 'Season only' } };
// free and paid reward at each of the 30 tiers. Totals match the plan: free 3,000 / 50 / 60, paid 6,000 / 300 / 120
const C2 = { c: 200 }, C1 = { c: 150 }, C5 = { c: 500 }, G1 = { g: 10 }, G5 = { g: 50 }, K1 = { k: 10 }, K2 = { k: 20 };
const TIERS = [[C2, LOOK.shirt], [K1, C5], [C2, K2], [G1, G5], [C2, C5], [C1, G5], [K1, LOOK.spr], [C2, C5], [G1, K2], [C2, C5], [C2, G5], [K1, C5], [C1, LOOK.beach], [C2, K2], [LOOK.pool, C5],
  [C2, G5], [G1, C5], [C2, K2], [K1, LOOK.mow], [C1, C5], [C1, G5], [G1, C5], [C1, K2], [K1, C5], [C1, LOOK.lounge], [C1, G5], [K1, C5], [G1, K2], [C1, C5], [LOOK.towel, LOOK.boom]];
const PASS = { no: 'Not bought', yes: 'Bought' }, DSTATE = { todo: 'Not played yet', ready: 'Match played', got: 'Collected' };
// the name plate's color on each banner, and the picture behind it
for (const [k, d] of Object.entries({ picnic: '#8f1509', chair: '#1d5a35', luau: '#07504d', camo: '#33391f', sunset: '#33164f', lights: '#101d38', race: '#141414', gold: '#7a4300', towel: '#0b5c86', lounge: '#a11550', guest: '#2a0a42', frat: '#7d0f06' })) { BANNERS[k].d = d; BANNERS[k].pic = 1; }
// what happens when your die sinks. Films are it/bo-<id>.webp, small pictures img/bo-<id>.jpg
const BOOMS = { cannonball: { n: 'Cannonball', own: 1 }, 'game-day': { n: 'Game Day', gold: 100 }, 'dice-storm': { n: 'Dice Storm', gold: 100 }, watermelon: { n: 'Watermelon', gold: 300 }, 'roman-candle': { n: 'Roman Candle', gold: 300 }, flamingo: { n: 'Flamingo', gold: 300 }, twister: { n: 'Twister', gold: 500 }, 'lights-out': { n: 'Lights Out', gold: 500 } };

HATS.sodahat = { n: 'Soda hat', pass: 1, invite: 20 }; // only from inviting twenty friends

/* The climb: what each trophy count gives. The one place to change it. Not seen by Divyesh yet.
   at: trophies, c: Coins, g: Diamond Dice, k: spares, i + id: an item, n: its name */
OUTFITS.flannel = { n: 'Flannel', pass: 1 }; OUTFITS.tux = { n: 'Tuxedo T-shirt', pass: 1 }; DICE.seaglass = { n: 'Sea glass', pass: 1 };
EMOTES.wave = { n: 'Wave', own: 1 }; EMOTES.swim = { n: 'Swim', pass: 1 }; EMOTES.flamingo = { n: 'Flamingo float', pass: 1 }; EMOTES.airguitar = { n: 'Air guitar', pass: 1 }; EMOTES.backflip = { n: 'Backflip', pass: 1 };
const CLIMB = [
  { at: 50, c: 100 }, { at: 100, k: 10 }, { at: 200, c: 150 },
  { at: 300, i: 'Banner', id: 'frat', n: 'Frat House banner', g: 10 },
  { at: 400, c: 200 }, { at: 500, i: 'Emote', id: 'airguitar', n: 'Air guitar emote' }, { at: 600, c: 250 },
  { at: 700, i: 'Outfit', id: 'flannel', n: 'Flannel outfit', g: 10 },
  { at: 800, k: 15 }, { at: 900, c: 300 }, { at: 1000, i: 'Emote', id: 'backflip', n: 'Backflip emote' }, { at: 1100, c: 300 },
  { at: 1200, i: 'Dice', id: 'seaglass', n: 'Sea glass die', g: 15 },
  { at: 1300, c: 350 }, { at: 1400, k: 20 }, { at: 1500, g: 15 }, { at: 1600, c: 400 }, { at: 1700, c: 450 },
  { at: 1800, i: 'Outfit', id: 'tux', n: 'Tuxedo T-shirt', g: 25 },
];

/* Custom cups and level rewards. Prices from the money plan. Not seen by Divyesh yet */
const CUPS = { red: { n: 'Red', own: 1 }, blue: { n: 'Blue', coins: 1500 }, green: { n: 'Green', coins: 1500 }, stripes: { n: 'Stripes', coins: 2500 }, picnic: { n: 'Picnic', gold: 100 }, gold: { n: 'Gold', gold: 300 } };
const lvPay = l => l < 8 ? 50 : 100; // Coins for reaching level l. Level l to the next takes l finished online matches

/* Today's picks: two Diamond Dice items a day at 20% off, one easy one (under 300) and one big one. Both lists are gone through in order before anything comes round again.
   The color is what stands behind it on its card */
const OFF = .2, EASY = [['Dice', 'disco', '#e02a1a'], ['Emote', 'sprinkler', '#ffc814'], ['Hat', 'cowboy', '#17a398'], ['Cup', 'picnic', '#ffc814'], ['Dice', 'melon', '#ffc814'], ['Banner', 'lights', '#ff6f9f'], ['Boom', 'dice-storm', '#141c33'], ['Emote', 'mower', '#ffc814'], ['Boom', 'game-day', '#141c33'], ['Banner', 'race', '#17a398']],
  LARGE = [['Outfit', 'tiedye', '#1f55d6'], ['Cup', 'gold', '#e02a1a'], ['Boom', 'twister', '#141c33'], ['Boom', 'flamingo', '#141c33'], ['Banner', 'gold', '#1f55d6'], ['Boom', 'lights-out', '#141c33'], ['Boom', 'roman-candle', '#141c33'], ['Boom', 'watermelon', '#141c33']];
const KNAME = { Outfit: 'Outfit', Hat: 'Hat', Glasses: 'Glasses', Dice: 'Die', Cup: 'Cups', Emote: 'Emote', Boom: 'Splash', Banner: 'Banner' };
