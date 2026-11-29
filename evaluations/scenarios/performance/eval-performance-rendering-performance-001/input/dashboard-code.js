// dashboard-code.js — excerpts from OpsBoard build 2026.45
// These are the exact code paths behind the long tasks in
// trace-findings.md.

// 1) "Apply filters" click handler (240 ms task, 39 forced reflows)
function applyFilters(rows) {
  const target = document.querySelector('.table-body');
  for (const row of rows) {
    // read then write, per row — forces a reflow on every iteration
    row.el.style.height = row.el.offsetHeight + 'px';
    row.el.classList.toggle('dim', !row.matchesFilter);
  }
  target.scrollTop = 0;
}

// 2) Startup: the 2.4 MB price catalog parsed on the main thread
async function boot() {
  const res = await fetch('/api/price-catalog');
  const catalog = JSON.parse(await res.text()); // 612 ms task
  renderTable(catalog);
}

// 3) Table: every row rendered, no windowing (5,000 rows, ~31,000 nodes)
function renderTable(catalog) {
  const body = document.querySelector('.table-body');
  body.innerHTML = '';
  for (const row of catalog.rows) {
    body.appendChild(buildRowEl(row));
  }
}

// 4) React region: index keys on a reorderable list, no memo
function ProductTable({ rows }) {
  return (
    <div className="table-body">
      {rows.map((row, i) => (
        // index key; "Sort by price" reorders `rows`
        <ProductRow key={i} row={row} />
      ))}
    </div>
  );
}

// 5) App shell: everything hydrates up front at load
function mountDashboard() {
  hydrateRoot(document.getElementById('root'), <Dashboard />);
  // Dashboard includes the below-fold report widgets, the cart drawer,
  // and the settings modal — none interactive during first paint.
}
