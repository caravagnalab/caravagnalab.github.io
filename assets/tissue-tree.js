const tissueTree = document.querySelector('#tissue-tree');
const pen = tissueTree.getContext('2d');

pen.lineCap = 'round';
pen.lineJoin = 'round';

function stroke(points, colour, width, dashed = false) {
  pen.beginPath();
  pen.moveTo(...points[0]);
  for (const point of points.slice(1)) pen.lineTo(...point);
  pen.setLineDash(dashed ? [8, 10] : []);
  pen.lineWidth = width + 5;
  pen.strokeStyle = '#090c22d9';
  pen.stroke();
  pen.lineWidth = width;
  pen.strokeStyle = colour;
  pen.stroke();
  pen.setLineDash([]);
}

function dot(x, y, colour, radius) {
  pen.beginPath();
  pen.arc(x, y, radius, 0, Math.PI * 2);
  pen.fillStyle = colour;
  pen.fill();
  pen.lineWidth = 2;
  pen.strokeStyle = '#090c22';
  pen.stroke();
}

const white = '#f4efff';
const lavender = '#efb9ff';
const blue = '#a9efff';
const amber = '#ffe4a0';

const shade = pen.createRadialGradient(235, 380, 35, 235, 380, 425);
shade.addColorStop(0, '#0b102ce6');
shade.addColorStop(.52, '#0b102ca8');
shade.addColorStop(1, '#0b102c00');
pen.fillStyle = shade;
pen.fillRect(0, 0, 1260, 840);

stroke([[83, 390], [173, 390]], white, 5);
stroke([[173, 247], [173, 530], [425, 530]], white, 5);
stroke([[173, 247], [278, 247]], white, 5);
stroke([[278, 167], [278, 327]], white, 5);
stroke([[278, 167], [425, 167]], lavender, 5);
stroke([[278, 327], [425, 327]], blue, 5);
dot(83, 390, white, 8);

const regions = [
  {
    colour: lavender, tip: [425, 167], link: [[425, 167], [564, 167], [614, 122], [902, 122]],
    outline: [[902,122],[921,91],[956,80],[995,90],[1024,113],[1035,146],[1010,181],[976,195],[937,179],[917,154],[902,122]]
  },
  {
    colour: blue, tip: [425, 327], link: [[425,327],[528,327],[570,369],[663,369]],
    outline: [[663,369],[674,333],[707,310],[750,310],[784,327],[807,359],[800,394],[766,414],[725,422],[685,406],[663,369]]
  },
  {
    colour: amber, tip: [425, 530], link: [[425,530],[616,530],[721,639],[896,639]],
    outline: [[896,639],[908,604],[939,575],[982,569],[1020,586],[1045,619],[1039,663],[1001,695],[959,700],[921,680],[896,639]]
  }
];

for (const { colour, tip, link, outline } of regions) {
  stroke(link, colour, 3, true);
  stroke(outline, colour, 4);
  dot(...tip, colour, 9);
}
