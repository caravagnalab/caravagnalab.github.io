const northItaly = [6.8, 15.1, 43.1, 47.6];
const italy = [6.4, 19.1, 36.4, 47.5];

function xy(lon, lat, bounds, width, height) {
  const [west, east, south, north] = bounds;
  return [(lon - west) / (east - west) * width, (north - lat) / (north - south) * height];
}

function paintItaly(pen, bounds, width, height) {
  pen.fillStyle = '#eceef6';
  pen.fillRect(0, 0, width, height);
  pen.strokeStyle = '#aaa0bd';
  pen.lineWidth = 1.1;
  borders.forEach((polygons, index) => {
    pen.fillStyle = index === 0 ? '#d9cce8' : '#f9f7fb';
    for (const polygon of polygons) {
      pen.beginPath();
      for (const ring of polygon) {
        ring.forEach(([lon, lat], index) => {
          const point = xy(lon, lat, bounds, width, height);
          if (index === 0) pen.moveTo(...point);
          else pen.lineTo(...point);
        });
        pen.closePath();
      }
      pen.fill('evenodd');
      pen.stroke();
    }
  });
}

for (const project of document.querySelectorAll('.funded-project')) {
  const slot = project.querySelector('.project-map-slot');
  const partners = [...project.querySelectorAll('.project-partner[data-city][data-lat][data-lon]')];
  if (!slot) continue;
  const canvas = document.createElement('canvas');
  canvas.width = 820;
  canvas.height = 600;
  canvas.setAttribute('aria-hidden', 'true');
  const pen = canvas.getContext('2d');
  if (!pen) continue;
  const frame = document.createElement('div');
  frame.className = 'research-map';
  frame.setAttribute('role', 'group');
  frame.setAttribute('aria-label', 'University of Trieste and partner locations in northern Italy');
  frame.append(canvas);
  paintItaly(pen, northItaly, canvas.width, canvas.height);

  pen.save();
  pen.translate(22, 400);
  pen.beginPath();
  pen.rect(0, 0, 135, 174);
  pen.clip();
  paintItaly(pen, italy, 135, 174);
  pen.strokeStyle = '#604584';
  pen.lineWidth = 2;
  const [left, top] = xy(northItaly[0], northItaly[3], italy, 135, 174);
  const [right, bottom] = xy(northItaly[1], northItaly[2], italy, 135, 174);
  pen.strokeRect(left, Math.max(0,top), right-left, bottom-Math.max(0,top));
  pen.restore();

  const locations = partners.map(partner => ({
    ...partner.dataset,
    label: partner.getAttribute('aria-label'),
    href: partner.href,
  }));
  locations.push({
    city: 'UniTS', lon: 13.796, lat: 45.659,
    labelPosition: 'above units-pin', label: 'University of Trieste',
    href: 'https://www.units.it/',
  });
  for (const location of locations) {
    const { city: cityName, lon, lat, labelPosition, label, href } = location;
    const [x, y] = xy(Number(lon), Number(lat), northItaly, canvas.width, canvas.height);
    const pin = document.createElement('a');
    pin.href = href;
    pin.setAttribute('aria-label', label + ' · ' + cityName);
    pin.className = 'research-map-pin ' + (labelPosition || 'below');
    pin.style.left = x / canvas.width * 100 + '%';
    pin.style.top = y / canvas.height * 100 + '%';
    const city = document.createElement('span');
    city.textContent = cityName;
    pin.append(city);
    frame.append(pin);
  }
  slot.append(frame);
}
