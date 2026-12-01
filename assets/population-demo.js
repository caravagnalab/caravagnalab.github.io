const demo = document.querySelector('#population-demo');
const pins = [...demo.querySelectorAll('.population-pin')];
const trend = demo.querySelector('#population-trend');
const heading = demo.querySelector('#population-title');
const bars = demo.querySelector('.population-bars');
const announcement = demo.querySelector('#population-announcement');
const times = ['Baseline', 'Follow-up 1', 'Follow-up 2'];
const populations = {
  A: { values: [52, 33, 22], position: ['19%', '73%'], colour: '#167788' },
  B: { values: [38, 42, 38], position: ['52%', '47%'], colour: '#8852ad' },
  C: { values: [10, 25, 40], position: ['82%', '22%'], colour: '#a37320' }
};
let activePin;

function selectPopulation(pin) {
  const name = pin.dataset.population;
  const { values, position, colour } = populations[name];
  activePin = pin;
  for (const item of pins) item.setAttribute('aria-pressed', String(item === pin));
  demo.style.setProperty('--spot-x', position[0]);
  demo.style.setProperty('--spot-y', position[1]);
  demo.style.setProperty('--trend-colour', colour);
  demo.classList.add('population-selected');
  heading.textContent = `Population ${name} over time`;
  bars.replaceChildren(...values.map((value, index) => {
    const row = document.createElement('li');
    const label = document.createElement('span');
    const track = document.createElement('span');
    const fill = document.createElement('span');
    const reading = document.createElement('strong');
    label.textContent = times[index];
    track.className = 'population-track';
    track.setAttribute('aria-hidden', 'true');
    fill.style.setProperty('--share', `${value}%`);
    fill.style.setProperty('--delay', `${index * 100}ms`);
    track.append(fill);
    reading.textContent = `${value}%`;
    row.append(label, track, reading);
    return row;
  }));
  trend.hidden = false;
  announcement.textContent = `Population ${name}: ${values.map((value, index) => `${times[index]} ${value}%`).join(', ')}.`;
}

for (const pin of pins) {
  pin.hidden = false;
  pin.addEventListener('click', () => selectPopulation(pin));
}
demo.querySelector('.population-hint').hidden = false;

demo.querySelector('.population-reset').addEventListener('click', () => {
  demo.classList.remove('population-selected');
  for (const pin of pins) pin.setAttribute('aria-pressed', 'false');
  trend.hidden = true;
  activePin.focus();
});


const slides = [...demo.querySelectorAll('.figure-slide')];
const toolbar = demo.querySelector('.figure-switch');
const views = [...toolbar.querySelectorAll('button')];
for (const view of views) {
  view.addEventListener('click', () => {
    slides.forEach((slide, index) => { slide.hidden = index !== Number(view.dataset.figure); });
    views.forEach(button => button.setAttribute('aria-pressed', String(button === view)));
  });
}
toolbar.hidden = false;

const canvas = demo.querySelector('#cell-tree');
const ctx = canvas.getContext('2d');
const treeButtons = [...demo.querySelectorAll('[data-branch]')];
const treeHint = demo.querySelector('.tree-hint');

const start = [44, 303];
const groups = {
  A: { colour: '#78dcec', fork: [276, 132], pairs: [
    { fork: [396, 83], tips: [[548, 47], [573, 101]] },
    { fork: [420, 174], tips: [[546, 150], [598, 198]] }
  ] },
  B: { colour: '#c7a2fd', fork: [354, 299], pairs: [
    { fork: [452, 259], tips: [[581, 240], [548, 284]] },
    { fork: [468, 349], tips: [[603, 330], [557, 378]] }
  ] },
  C: { colour: '#f5cb79', fork: [771, 455], pairs: [
    { fork: [847, 405], tips: [[925, 363], [970, 416]] },
    { fork: [865, 502], tips: [[938, 478], [979, 544]] }
  ] }
};

const commonColour = '#aea9c9';
const firstSplit = [130, 303];
const secondSplit = [237, 346];
const edges = [];
const branches = [];

function addEdge(from, to, colour = commonColour) {
  const edge = { from, to, colour };
  edges.push(edge);
  return edge;
}

const trunk = addEdge(start, firstSplit);
const shared = addEdge(firstSplit, secondSplit);
for (const [name, { colour, fork, pairs }] of Object.entries(groups)) {
  const isEarly = name === 'A';
  const stem = addEdge(isEarly ? firstSplit : secondSplit, fork, colour);
  const ancestry = isEarly ? [trunk, stem] : [trunk, shared, stem];

  for (const pair of pairs) {
    const split = addEdge(fork, pair.fork, colour);
    for (const tip of pair.tips) {
      const terminal = addEdge(pair.fork, tip, colour);
      branches.push({ name, index: branches.length, tip, path: [...ancestry, split, terminal] });
    }
  }
}

const messages = {
  A: 'A branches early. Its descendants are shown before treatment.',
  B: 'B and the gold lineage share a more recent common ancestor. B’s descendants are shown before treatment.',
  C: 'The gold lineage persists through treatment and branches again at follow-up.'
};
let selection = null;
let frame;

function line(points, colour, width) {
  ctx.beginPath();
  ctx.moveTo(...points[0]);
  for (let i = 1; i < points.length - 1; i++) {
    const [x,y] = points[i];
    const [nx,ny] = points[i + 1];
    ctx.quadraticCurveTo(x,y,(x+nx)/2,(y+ny)/2);
  }
  ctx.lineTo(...points.at(-1));
  ctx.strokeStyle = colour;
  ctx.lineWidth = width;
  ctx.lineCap = 'round';
  ctx.stroke();
}

function drawEdge({ from: [x0, y0], to: [x1, y1] }, colour, width) {
  const bend = (x1 - x0) * .46;
  ctx.beginPath();
  ctx.moveTo(x0, y0);
  ctx.bezierCurveTo(x0 + bend, y0, x1 - bend, y1, x1, y1);
  ctx.strokeStyle = colour;
  ctx.lineWidth = width;
  ctx.lineCap = 'round';
  ctx.stroke();
}

function drawCell(x,y,r,colour,seed) {
  ctx.beginPath();
  for (let i = 0; i <= 36; i++) {
    const a = i * Math.PI / 18;
    const radius = r * (1 + .11 * Math.sin(3*a+seed) + .07 * Math.cos(5*a-seed));
    const point = [x + radius * Math.cos(a), y + radius * .84 * Math.sin(a)];
    if (i === 0) ctx.moveTo(...point);
    else ctx.lineTo(...point);
  }
  ctx.closePath();
  ctx.fillStyle = colour + '35';
  ctx.fill();
  ctx.strokeStyle = colour;
  ctx.lineWidth = 1.7;
  ctx.stroke();
  ctx.beginPath();
  ctx.ellipse(x+1,y,r*.36,r*.26,seed,0,Math.PI*2);
  ctx.fillStyle = colour + 'aa';
  ctx.fill();
}

function draw(progress = 1) {
  ctx.clearRect(0,0,1040,600);
  ctx.fillStyle = '#171a34';
  ctx.fillRect(0,0,1040,600);
  ctx.fillStyle = '#22233e';
  ctx.fillRect(626,0,55,600);
  for (const x of [126,319,651,850]) line([[x,22],[x,574]], x === 651 ? '#8580a3' : '#303451', x === 651 ? 2 : 1);
  ctx.globalAlpha = selection ? .24 : .82;
  for (const edge of edges) drawEdge(edge, edge.colour, 2.8);
  ctx.globalAlpha = 1;
  if (selection) {
    ctx.save();
    ctx.beginPath();
    ctx.rect(0,0,1040 * progress,600);
    ctx.clip();
    const colour = groups[selection.name].colour;
    const paths = selection.index === undefined ? branches.filter(branch => branch.name === selection.name) : [selection];
    const selectedEdges = new Set(paths.flatMap(branch => branch.path));
    for (const edge of selectedEdges) {
      drawEdge(edge, colour + '30', 12);
      drawEdge(edge, colour, 4.5);
    }
    ctx.restore();
  }
  for (const {name,index,tip:[x,y]} of branches) {
    const active = !selection || selection.name === name && (selection.index === undefined || selection.index === index);
    ctx.globalAlpha = active ? 1 : .26;
    const colour = groups[name].colour;
    drawCell(x,y,15,colour,index);
    drawCell(x+24,y-12,9,colour,index+2);
    drawCell(x+24,y+12,8,colour,index+3);
  }
  ctx.globalAlpha = 1;
  for (const point of [firstSplit, secondSplit]) {
    ctx.beginPath();
    ctx.arc(...point, 3.2, 0, Math.PI * 2);
    ctx.fillStyle = commonColour;
    ctx.fill();
  }
  drawCell(...start,11,'#e0ddf8',2);
}

function selectLineage(next) {
  selection = selection?.name === next.name && selection?.index === next.index ? null : next;
  treeButtons.forEach(button => button.setAttribute('aria-pressed', String(button.dataset.branch === selection?.name)));
  treeHint.textContent = selection ? messages[selection.name] : 'Select a cell or a lineage to trace its ancestry.';
  cancelAnimationFrame(frame);
  if (!selection || matchMedia('(prefers-reduced-motion: reduce)').matches) {
    draw();
    return;
  }
  const launched = performance.now();
  function animate(now) {
    const elapsed = Math.min(1,(now-launched)/1200);
    draw(1 - (1-elapsed)**1.4);
    if (elapsed < 1) frame = requestAnimationFrame(animate);
  }
  frame = requestAnimationFrame(animate);
}

for (const button of treeButtons) {
  button.addEventListener('click', () => selectLineage({ name: button.dataset.branch }));
}
canvas.addEventListener('click', event => {
  const box = canvas.getBoundingClientRect();
  const x = (event.clientX - box.left) * canvas.width / box.width;
  const y = (event.clientY - box.top) * canvas.height / box.height;
  const hit = branches.find(({tip: [tx,ty]}) => Math.hypot(x-tx-8,y-ty) < 38);
  if (hit) selectLineage(hit);
});
draw();

{
  const stateView = demo.querySelector('.figure-cell-states');
  const map = demo.querySelector('#cell-state-map');
  const brush = map.getContext('2d');
  const modeButtons = [...stateView.querySelectorAll('[data-modality]')];
  const cloneButtons = [...stateView.querySelectorAll('[data-clone]')];
  const note = demo.querySelector('#cell-state-note');
  const measure = demo.querySelector('#cell-measure');
  const modes = {
    rna: { title: 'Gene expression', centres: [[220,320],[430,188],[664,356],[800,180]] },
    chromatin: { title: 'Chromatin accessibility', centres: [[260,173],[579,158],[454,418],[820,345]] }
  };
  const mixtures = [['A','A','A','B'], ['A','B','B','C'], ['B','B','C','C'], ['B','C','C','C']];
  const offsets = [[-20,10],[34,-25],[-14,-27]];
  const palette = { A: '#78dcec', B: '#c7a2fd', C: '#f5cb79' };
  const cloneIndex = { A: 0, B: 1, C: 2 };
  let seed = 4207;
  function random() {
    seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0;
    return seed / 4294967296;
  }

  const cells = modes.rna.centres.flatMap(([x,y], state) =>
    Array.from({ length: 76 }, (_, index) => {
      const clone = mixtures[state][index % 4];
      const angle = random() * Math.PI * 2;
      const radius = Math.sqrt(random());
      const dx = Math.cos(angle) * radius * (103 + 12 * (state % 2));
      const dy = Math.sin(angle) * radius * (68 + 10 * (state % 3));
      const target = random() < .24 ? (state + (clone === 'C' ? 3 : 1)) % 4 : state;
      const [tx,ty] = modes.chromatin.centres[target];
      const [ox,oy] = offsets[cloneIndex[clone]];
      const rna = [x + dx, y + dy + dx * (state % 2 ? .3 : -.35)];
      const chromatin = [tx + .58*dx - .52*dy + ox, ty + .56*dx + .8*dy + oy];
      return { clone, r: 2.8 + random()*2.2, rna, chromatin, x: rna[0], y: rna[1] };
    })
  );
  let mode = 'rna';
  let focusedClone = null;
  let motion;

  function drawStates() {
    brush.fillStyle = '#171a34';
    brush.fillRect(0,0,map.width,map.height);
    brush.lineWidth = 1;
    brush.strokeStyle = '#303451';
    brush.beginPath();
    for (let x = 95; x < 1040; x += 141) {
      brush.moveTo(x,36);
      brush.lineTo(x,548);
    }
    for (let y = 116; y < 548; y += 86) {
      brush.moveTo(64,y);
      brush.lineTo(977,y);
    }
    brush.stroke();
    for (const cell of cells) {
      brush.globalAlpha = focusedClone && cell.clone !== focusedClone ? .16 : .86;
      brush.fillStyle = palette[cell.clone];
      brush.beginPath();
      brush.arc(cell.x, cell.y, cell.r, 0, Math.PI * 2);
      brush.fill();
    }
    brush.globalAlpha = 1;
  }

  function describe() {
    const title = modes[mode].title;
    measure.textContent = title;
    const context = focusedClone === 'C' ? 'The resistant clone appears across multiple states.'
      : focusedClone ? `Cells from clone ${focusedClone} are highlighted across the map.`
      : 'Nearby points have similar profiles. Colours identify clones.';
    note.textContent = `${title}. ${context}`;
    map.setAttribute('aria-label', `Each point represents a cell. ${note.textContent}`);
  }

  function focusClone(clone) {
    focusedClone = clone;
    cloneButtons.forEach(button => button.setAttribute('aria-pressed', String(button.dataset.clone === clone)));
    drawStates();
    describe();
  }

  function changeMode(next) {
    if (mode === next) return;
    mode = next;
    modeButtons.forEach(button => button.setAttribute('aria-pressed', String(button.dataset.modality === mode)));
    describe();
    cancelAnimationFrame(motion);
    if (matchMedia('(prefers-reduced-motion: reduce)').matches) {
      for (const cell of cells) [cell.x,cell.y] = cell[mode];
      drawStates();
      return;
    }
    const origins = cells.map(({x,y}) => [x,y]);
    const startTime = performance.now();
    function animate(now) {
      const progress = Math.min(1, (now - startTime) / 800);
      const position = progress * progress * (3 - 2*progress);
      cells.forEach((cell, index) => {
        const [fromX,fromY] = origins[index];
        const [toX,toY] = cell[mode];
        cell.x = fromX + (toX - fromX)*position;
        cell.y = fromY + (toY - fromY)*position;
      });
      drawStates();
      if (progress < 1) motion = requestAnimationFrame(animate);
    }
    motion = requestAnimationFrame(animate);
  }

  modeButtons.forEach(button => button.addEventListener('click', () => changeMode(button.dataset.modality)));
  cloneButtons.forEach(button => button.addEventListener('click', () => {
    const clone = button.dataset.clone;
    focusClone(clone === focusedClone ? null : clone);
  }));
  map.addEventListener('click', event => {
    const rect = map.getBoundingClientRect();
    const x = (event.clientX - rect.left) * map.width / rect.width;
    const y = (event.clientY - rect.top) * map.height / rect.height;
    let nearest;
    let distance = 25;
    for (const cell of cells) {
      const gap = Math.hypot(cell.x - x, cell.y - y);
      if (gap < distance) {
        nearest = cell;
        distance = gap;
      }
    }
    if (nearest) focusClone(nearest.clone === focusedClone ? null : nearest.clone);
  });
  // Carry a highlighted lineage into the state map.
  toolbar.querySelector('[data-figure="1"]').addEventListener('click', () => {
    if (selection) focusClone(selection.name);
  });
  drawStates();
}
