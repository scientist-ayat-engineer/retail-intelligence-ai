(async () => {
const q = s => document.querySelector(s);
const home = q("#home"), orbit = q("#orbit"), tape = q(".tape");
q(".brand").innerHTML = "🛍️ NEXORA<br><small>Retail Intelligence</small>";
const names = {home:"Overview", dash:"Sales analytics", chat:"AI agents", explore:"RAG knowledge hub"};
for (const [p, n] of Object.entries(names)) q(`nav [data-p=${p}]`).textContent = n;

const blocks = [[0,95,34],[38,72,26],[68,108,30],[102,55,24],[130,88,36],[170,104,30],[306,92,32],[342,66,26],[372,100,36],[412,80,28],[444,110,36]];
const sky = `<svg class="sky" viewBox="0 0 480 160" aria-hidden="true">${blocks.map(([x,y,w]) => `<rect x="${x}" y="${y}" width="${w}" height="${150-y}" fill="#10265c"/>` + [0,1,2,3].map(i => `<rect x="${x+5+(i%2)*12}" y="${y+8+i*9}" width="4" height="3" fill="#ffd27a"/>`).join("")).join("")}<g class="minar" fill="#eaf6ff"><path d="M205 150Q232 143 238 118L246 138L253 45H267L274 138L282 118Q288 143 315 150Z"/><rect x="249" y="40" width="22" height="6"/><rect x="254" y="24" width="12" height="16"/><path d="M254 24Q260 8 266 24Z"/><rect x="259" y="2" width="2" height="12"/></g><path d="M0 151H480" stroke="#22d3ee" stroke-width="2"/></svg>`;
q("nav").insertAdjacentHTML("beforeend", `<div class="side">${sky}<p>Smarter decisions.<br><em>Stronger business.</em></p></div>`);
home.innerHTML = `<div class="nx">
<div class="top"><button class="find">🔍 Search anything… (Ctrl K)</button><span class="chip">📅 Last 6 months</span><span class="chip"><b class="av">AA</b> Anushay Ayat</span></div>
<div class="hero"><h1>Retail Intelligence <em>Overview</em></h1><p>Your business, understood at every layer. January to June 2026.</p>
${sky}<div class="tag">AI-powered insights<br>for a smarter tomorrow</div></div>
<div class="grid kp" id="nxk"></div>
<div class="grid wide"><div class="card"><h3>Monthly revenue (PKR M)</h3><div id="nxm"></div></div><div class="card"><h3>Customer review categories</h3><div id="nxd"></div></div></div>
<div class="grid four"><div class="card"><h3>🏆 Top products (PKR M)</h3><div id="nxt"></div></div><div class="card"><h3>🛡️ Defect complaint rate (%)</h3><div id="nxr"></div></div><div class="card"><h3>AI agent network</h3><div id="nxa"></div></div><div class="card"><h3>💡 Latest AI insight</h3><p id="nxi"></p><button class="on" data-p="chat">View details →</button></div></div></div>`;
orbit.hidden = true; q(".nx").append(orbit);
const nodes = [["📊","Data analyst",150,35],["🏷️","Classification",255,105],["⭐","Recommendation",220,215],["📚","Knowledge",80,215],["👤","Manager",45,105]];
q("#nxa").innerHTML = `<svg viewBox="0 0 300 260">${nodes.map(([,, x, y], i) => `<path d="M150 135L${x} ${y}" stroke="#2b6cd9" stroke-width="2"/><path class="flow" style="animation-delay:-${i*.4}s" d="M150 135L${x} ${y}"/>`).join("")}<circle class="hub" cx="150" cy="135" r="40"/><text x="150" y="132" class="w">NEXORA</text><text x="150" y="148" class="w">AI</text>${nodes.map(([i, n, x, y]) => `<circle cx="${x}" cy="${y}" r="23" class="nd"/><text x="${x}" y="${y+6}" style="font-size:18px">${i}</text><text x="${x}" y="${y+38}">${n}</text>`).join("")}</svg>`;
q(".nx").append(tape);
q(".find").onclick = () => q("#open").click();

const d = await (await fetch("/api/data")).json();
const last = d.monthly.at(-1), prev = d.monthly.at(-2);
const kpi = [["Net revenue, PKR M", d.kpis[0], "#22d3ee", `June vs May: ${((last/prev-1)*100).toFixed(1)}%`],
  ["Orders", d.kpis[1], "#9b5cff", "After removing duplicates"],
  ["Defect complaints", d.kpis[3], "#ff6b9a", "From customer reviews"],
  ["Customer reviews", d.kpis[2], "#3ff0c2", "All classified"]];
q("#nxk").innerHTML = kpi.map(([t,,c,s], i) => `<div class="card" style="--k:${c}"><b class="ic">${["💰","🛒","⚠️","💬"][i]}</b><div><p>${t}</p><span class="nk">0</span><p>${s}</p></div>${i ? "" : `<svg class="spark" viewBox="0 0 100 30"><polyline points="${d.monthly.map((v, j) => `${j*20},${28-(v-Math.min(...d.monthly))*11}`).join(" ")}"/></svg>`}</div>`).join("");
document.querySelectorAll(".nk").forEach((el, i) => {
  let start;
  const step = t => { start ??= t; const k = Math.min((t - start) / 1600, 1);
    el.textContent = (kpi[i][1] * (1 - (1 - k) ** 3)).toLocaleString("en", {maximumFractionDigits: i ? 0 : 1});
    if (k < 1) requestAnimationFrame(step); };
  requestAnimationFrame(step);
});
const low = Math.min(...d.monthly) - 2, high = Math.max(...d.monthly);
const pt = d.monthly.map((v, i) => [35 + i * 106, 190 - (v - low) / (high - low) * 150]);
q("#nxm").innerHTML = `<svg viewBox="0 0 600 230"><path class="area" d="M35 200L${pt.join("L")}L565 200Z"/><path class="line" d="M${pt.join("L")}"/>${pt.map(([x,y], i) => `<circle cx="${x}" cy="${y}" r="5" fill="#22d3ee"/><text x="${x}" y="${y-14}">${d.monthly[i]}</text><text x="${x}" y="222">${["Jan","Feb","Mar","Apr","May","Jun"][i]}</text>`).join("")}</svg>`;
const colors = ["#3ff0c2","#1e8fff","#ff6b9a","#ffc857","#9b5cff"];
let at = 0;
const cats = Object.entries(d.categories);
q("#nxd").innerHTML = `<svg class="donut" viewBox="0 0 260 260">${cats.map(([, v], i) => { const p = v / d.kpis[2] * 100, o = -at; at += p;
  return `<circle cx="130" cy="130" r="100" pathLength="100" stroke="${colors[i]}" transform="rotate(-90 130 130)" style="stroke-dasharray:${p-.6} ${100.6-p};stroke-dashoffset:${o}"/>`; }).join("")}<text x="130" y="135">${d.kpis[2].toLocaleString("en")} reviews</text></svg>` +
  cats.map(([n, v], i) => `<div class="key"><span><i style="background:${colors[i]}"></i>${n}</span><span>${(v / d.kpis[2] * 100).toFixed(1)}%</span></div>`).join("");
const bars = (id, col) => {
  const rows = [...d.products].sort((a, b) => b[col] - a[col]).slice(0, 5);
  q(id).innerHTML = rows.map((r, i) => `<div class="bar"><span>${({Cooler:"❄️","Air Fryer":"🍟",Headphones:"🎧",Fan:"🌀",Webcam:"📷",Earbuds:"🎵",Mouse:"🖱️",Speaker:"🔊",Lamp:"💡"})[r[0]] || "📦"} ${r[0]}</span><span><i style="width:${r[col]/rows[0][col]*100}%;animation-delay:${i*.1}s"></i></span><span>${r[col]}</span></div>`).join("");
  return rows[0];
};
bars("#nxt", 1);
const worst = bars("#nxr", 2);
q("#nxi").textContent = `Check quality for ${worst[0]} first: it has the highest defect complaint rate (${worst[2]}%).`;
})();