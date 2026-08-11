let currentTab = 'dashboard';

document.addEventListener('DOMContentLoaded', () => {
  renderTab('dashboard');
});

function switchTab(tabId) {
  currentTab = tabId;
  renderTab(tabId);
}

function renderTab(tabId) {
  const main = document.getElementById('main-content');
  if (tabId === 'dashboard') {
    main.innerHTML = `
      <div class="p-8 rounded-3xl glass-card border border-amber-500/20 bg-gradient-to-r from-amber-950/30 via-orange-950/20 to-slate-900">
        <span class="px-3 py-1 rounded-full text-xs font-bold uppercase tracking-wider bg-amber-500/10 text-amber-400 border border-amber-500/20 inline-block mb-3">
          MATLAB Scientific & Computational Studio
        </span>
        <h1 class="text-3xl font-extrabold text-slate-100 tracking-tight">MATLAB Engineering Mathematics & Simulation Studio</h1>
        <p class="text-slate-300 text-sm mt-2 leading-relaxed">
          Analyze. Compute. Simulate. Visualize. Understand. A unified computational laboratory platform for Fourier & Z-transforms, RK4 numerical ODE solvers, FTCS heat/wave PDE simulations, Markov chains, MTTF reliability, and linear programming optimization.
        </p>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
        <div class="p-5 rounded-2xl glass-card">
          <div class="text-xs text-slate-400 font-semibold uppercase">Studio Modules</div>
          <div class="text-2xl font-black text-slate-100 mt-1">13 Modules</div>
          <div class="text-xs text-slate-500 mt-0.5">Comprehensive Coverage</div>
        </div>
        <div class="p-5 rounded-2xl glass-card">
          <div class="text-xs text-slate-400 font-semibold uppercase">Lab Experiments</div>
          <div class="text-2xl font-black text-amber-400 mt-1">10 Experiments</div>
          <div class="text-xs text-slate-500 mt-0.5">Syllabus Aligned</div>
        </div>
        <div class="p-5 rounded-2xl glass-card">
          <div class="text-xs text-slate-400 font-semibold uppercase">Core Algorithms</div>
          <div class="text-2xl font-black text-teal-400 mt-1">10 Solvers</div>
          <div class="text-xs text-slate-500 mt-0.5">Explicit Step Calculations</div>
        </div>
        <div class="p-5 rounded-2xl glass-card">
          <div class="text-xs text-slate-400 font-semibold uppercase">Visualizations</div>
          <div class="text-2xl font-black text-sky-400 mt-1">2D/3D & Animations</div>
          <div class="text-xs text-slate-500 mt-0.5">Plotly Scientific Graphs</div>
        </div>
      </div>
    `;
  } else if (tabId === 'ode') {
    main.innerHTML = `
      <div class="space-y-6">
        <div>
          <h2 class="text-2xl font-extrabold text-slate-100">Numerical ODE Solver — 4th-Order Runge-Kutta (RK4)</h2>
          <p class="text-xs text-slate-400 mt-1">Explicit calculation of K1, K2, K3, K4 intermediate values per step with absolute error comparison against analytical exact solution.</p>
        </div>

        <div class="p-6 rounded-2xl glass-card grid grid-cols-1 md:grid-cols-4 gap-4">
          <div>
            <label class="text-xs font-semibold text-slate-400">ODE dy/dx = f(x,y)</label>
            <input id="rk4-f" type="text" value="y * (1 - 2*x)" class="w-full bg-slate-950 border border-slate-800 rounded-xl p-2 text-xs font-mono text-amber-300 mt-1">
          </div>
          <div>
            <label class="text-xs font-semibold text-slate-400">Initial x0, y0</label>
            <div class="flex gap-2 mt-1">
              <input id="rk4-x0" type="number" value="0.0" step="0.1" class="w-1/2 bg-slate-950 border border-slate-800 rounded-xl p-2 text-xs font-mono text-slate-200">
              <input id="rk4-y0" type="number" value="1.0" step="0.1" class="w-1/2 bg-slate-950 border border-slate-800 rounded-xl p-2 text-xs font-mono text-slate-200">
            </div>
          </div>
          <div>
            <label class="text-xs font-semibold text-slate-400">Final xn & Step h</label>
            <div class="flex gap-2 mt-1">
              <input id="rk4-xn" type="number" value="1.0" step="0.1" class="w-1/2 bg-slate-950 border border-slate-800 rounded-xl p-2 text-xs font-mono text-slate-200">
              <input id="rk4-h" type="number" value="0.1" step="0.01" class="w-1/2 bg-slate-950 border border-slate-800 rounded-xl p-2 text-xs font-mono text-slate-200">
            </div>
          </div>
          <div class="flex items-end">
            <button onclick="runRk4()" class="w-full py-2.5 rounded-xl bg-amber-500 text-slate-950 font-bold text-xs hover:bg-amber-400">Run RK4 Solver</button>
          </div>
        </div>

        <div id="rk4-plot" class="p-6 rounded-2xl glass-card min-h-[350px]"></div>
        <div id="rk4-table-container" class="p-6 rounded-2xl glass-card space-y-3"></div>
      </div>
    `;
    runRk4();
  } else if (tabId === 'heat') {
    main.innerHTML = `
      <div class="space-y-6">
        <div>
          <h2 class="text-2xl font-extrabold text-slate-100">PDE Simulation — 1D Heat Equation (FTCS Scheme)</h2>
          <p class="text-xs text-slate-400 mt-1">Simulate thermal dissipation u_t = alpha * u_xx with FTCS finite difference stability check r = alpha * dt / dx^2 <= 0.5.</p>
        </div>

        <div class="p-6 rounded-2xl glass-card grid grid-cols-1 md:grid-cols-5 gap-4">
          <div>
            <label class="text-xs font-semibold text-slate-400">Rod Length L</label>
            <input id="heat-L" type="number" value="1.0" step="0.1" class="w-full bg-slate-950 border border-slate-800 rounded-xl p-2 text-xs font-mono text-slate-200 mt-1">
          </div>
          <div>
            <label class="text-xs font-semibold text-slate-400">Time T</label>
            <input id="heat-T" type="number" value="0.2" step="0.05" class="w-full bg-slate-950 border border-slate-800 rounded-xl p-2 text-xs font-mono text-slate-200 mt-1">
          </div>
          <div>
            <label class="text-xs font-semibold text-slate-400">Grid Nx, Nt</label>
            <div class="flex gap-2 mt-1">
              <input id="heat-Nx" type="number" value="20" class="w-1/2 bg-slate-950 border border-slate-800 rounded-xl p-2 text-xs font-mono text-slate-200">
              <input id="heat-Nt" type="number" value="100" class="w-1/2 bg-slate-950 border border-slate-800 rounded-xl p-2 text-xs font-mono text-slate-200">
            </div>
          </div>
          <div>
            <label class="text-xs font-semibold text-slate-400">Diffusivity alpha</label>
            <input id="heat-alpha" type="number" value="0.01" step="0.005" class="w-full bg-slate-950 border border-slate-800 rounded-xl p-2 text-xs font-mono text-slate-200 mt-1">
          </div>
          <div class="flex items-end">
            <button onclick="runHeat()" class="w-full py-2.5 rounded-xl bg-amber-500 text-slate-950 font-bold text-xs hover:bg-amber-400">Run Heat PDE</button>
          </div>
        </div>

        <div id="heat-status" class="p-4 rounded-xl text-xs font-mono"></div>
        <div id="heat-plot" class="p-6 rounded-2xl glass-card min-h-[380px]"></div>
      </div>
    `;
    runHeat();
  } else if (tabId === 'viva') {
    main.innerHTML = `
      <div class="space-y-6 max-w-4xl mx-auto">
        <div>
          <h2 class="text-2xl font-extrabold text-slate-100">MATLAB Engineering Viva Mode</h2>
          <p class="text-xs text-slate-400 mt-1">University examination questions & theoretical explanations for numerical computing modules.</p>
        </div>
        <div id="viva-container" class="space-y-4"></div>
      </div>
    `;
    loadViva();
  } else {
    main.innerHTML = `<div class="p-8 text-center text-slate-400 text-sm">Module ${tabId} loaded. Select RK4, Heat PDE, or Viva Mode from navigation.</div>`;
  }
}

async function runRk4() {
  const f_expr = document.getElementById('rk4-f').value;
  const x0 = parseFloat(document.getElementById('rk4-x0').value);
  const y0 = parseFloat(document.getElementById('rk4-y0').value);
  const xn = parseFloat(document.getElementById('rk4-xn').value);
  const h = parseFloat(document.getElementById('rk4-h').value);

  const res = await fetch('/api/compute/rk4', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ f_expr, x0, y0, xn, h })
  }).then(r => r.json());

  // Render Plotly line chart
  const trace1 = { x: res.x, y: res.y_num, mode: 'lines+markers', name: 'RK4 Numerical', line: { color: '#f59e0b', width: 3 } };
  const trace2 = { x: res.x, y: res.y_exact, mode: 'lines', name: 'Analytical Exact', line: { color: '#38bdf8', dash: 'dash' } };
  Plotly.newPlot('rk4-plot', [trace1, trace2], {
    title: 'RK4 Solution vs Exact Analytical Solution',
    xaxis: { title: 'x' },
    yaxis: { title: 'y(x)' },
    paper_bgcolor: 'transparent',
    plot_bgcolor: 'transparent',
    font: { color: '#94a3b8' }
  });

  // Render Table of K1, K2, K3, K4 steps
  let tableHtml = `
    <h4 class="font-bold text-slate-100 text-sm mb-2">Step-by-Step RK4 Calculation Table (K1, K2, K3, K4 Values)</h4>
    <div class="overflow-x-auto">
      <table class="w-full text-left text-xs font-mono text-slate-300">
        <thead class="bg-slate-900 text-amber-400 uppercase text-[10px]">
          <tr><th class="p-2">Step i</th><th class="p-2">x_i</th><th class="p-2">y_i</th><th class="p-2">K1</th><th class="p-2">K2</th><th class="p-2">K3</th><th class="p-2">K4</th><th class="p-2">y_{i+1}</th></tr>
        </thead>
        <tbody class="divide-y divide-slate-800">
  `;
  res.k_table.forEach(r => {
    tableHtml += `<tr><td class="p-2">${r.step}</td><td class="p-2">${r.x}</td><td class="p-2">${r.y}</td><td class="p-2 text-sky-300">${r.K1}</td><td class="p-2 text-sky-300">${r.K2}</td><td class="p-2 text-sky-300">${r.K3}</td><td class="p-2 text-sky-300">${r.K4}</td><td class="p-2 text-amber-400 font-bold">${r.y_next}</td></tr>`;
  });
  tableHtml += `</tbody></table></div>`;
  document.getElementById('rk4-table-container').innerHTML = tableHtml;
}

async function runHeat() {
  const L = parseFloat(document.getElementById('heat-L').value);
  const T = parseFloat(document.getElementById('heat-T').value);
  const Nx = parseInt(document.getElementById('heat-Nx').value);
  const Nt = parseInt(document.getElementById('heat-Nt').value);
  const alpha = parseFloat(document.getElementById('heat-alpha').value);

  const res = await fetch('/api/compute/heat', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ L, T, Nx, Nt, alpha })
  }).then(r => r.json());

  const statusEl = document.getElementById('heat-status');
  statusEl.innerText = res.status_msg;
  statusEl.className = `p-4 rounded-xl text-xs font-mono ${res.is_stable ? 'bg-emerald-500/10 border border-emerald-500/20 text-emerald-400' : 'bg-rose-500/10 border border-rose-500/20 text-rose-400'}`;

  // Surface plot u(x,t)
  const data = [{
    z: res.u_matrix,
    x: res.x,
    y: res.t,
    type: 'surface',
    colorscale: 'Viridis'
  }];

  Plotly.newPlot('heat-plot', data, {
    title: '1D Heat Equation Thermal Dissipation Surface u(x,t)',
    scene: {
      xaxis: { title: 'Position x' },
      yaxis: { title: 'Time t' },
      zaxis: { title: 'Temperature u' }
    },
    paper_bgcolor: 'transparent',
    plot_bgcolor: 'transparent',
    font: { color: '#94a3b8' }
  });
}

async function loadViva() {
  const res = await fetch('/api/viva/questions').then(r => r.json());
  let html = '';
  res.questions.forEach(q => {
    html += `
      <div class="p-5 rounded-2xl glass-card space-y-2">
        <span class="px-2.5 py-0.5 rounded-full text-[10px] font-bold bg-amber-500/10 text-amber-400 border border-amber-500/20">${q.module}</span>
        <h4 class="font-bold text-slate-100 text-sm">${q.question}</h4>
        <p class="text-xs text-slate-300 leading-relaxed font-sans">${q.answer}</p>
      </div>
    `;
  });
  document.getElementById('viva-container').innerHTML = html;
}
