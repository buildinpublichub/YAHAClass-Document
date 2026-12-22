const STORAGE_KEY = 'subtracker_items_v1';

const DEFAULT_ITEMS = [
  { id: '1', name: 'Google AI Pro', category: 'AI 工具', amount: 19.99, cycle: 'monthly', next_renewal: '2026-12-22', status: 'active' },
  { id: '2', name: 'iCloud+ 2TB', category: '云存储', amount: 9.99, cycle: 'monthly', next_renewal: '2026-12-25', status: 'active' },
  { id: '3', name: 'YouTube Premium', category: '影音娱乐', amount: 13.99, cycle: 'monthly', next_renewal: '2026-12-21', status: 'active' },
  { id: '4', name: 'Notion Plus', category: '效率办公', amount: 120.0, cycle: 'yearly', next_renewal: '2027-01-15', status: 'active' },
];

let items = loadItems();

function loadItems() {
  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    if (raw) return JSON.parse(raw);
  } catch (e) {}
  return DEFAULT_ITEMS.slice();
}

function saveItems() {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(items));
}

function render() {
  const summary = window.SubLogic.summarize(items, '2026-12-18');
  document.getElementById('monthlyTotal').textContent = `$${summary.monthlyTotal.toFixed(2)}`;
  document.getElementById('yearlyTotal').textContent = `$${summary.yearlyTotal.toFixed(2)}`;
  document.getElementById('activeCountMeta').textContent = `${summary.activeCount} 项活跃订阅`;
  document.getElementById('pausedCountMeta').textContent = `${summary.pausedCount} 项已暂停（不计入）`;
  document.getElementById('upcomingCount').textContent = `${summary.upcoming.length} 项`;
  document.getElementById('upcomingPreview').textContent = summary.upcoming.length
    ? summary.upcoming.slice(0, 2).map((u) => `${u.name} (${u.next_renewal.slice(5)})`).join('、')
    : '暂无临近扣款';

  const cycleFilter = document.getElementById('cycleFilter').value;
  const statusFilter = document.getElementById('statusFilter').value;
  const filtered = items.filter((item) => {
    if (cycleFilter !== 'all' && item.cycle !== cycleFilter) return false;
    if (statusFilter !== 'all' && item.status !== statusFilter) return false;
    return true;
  });

  const tbody = document.getElementById('subTableBody');
  tbody.innerHTML = '';
  for (const item of filtered) {
    const tr = document.createElement('tr');
    const monthly = window.SubLogic.toMonthly(item).toFixed(2);
    const cycleLabel = item.cycle === 'yearly' ? '年付' : '月付';
    tr.innerHTML = `
      <td><strong>${escapeHtml(item.name)}</strong></td>
      <td><span class="pill pill-cat">${escapeHtml(item.category)}</span></td>
      <td>$${Number(item.amount).toFixed(2)} / ${cycleLabel}</td>
      <td>$${monthly}</td>
      <td>${escapeHtml(item.next_renewal)}</td>
      <td><span class="pill ${item.status === 'active' ? 'pill-active' : 'pill-paused'}">${item.status === 'active' ? '活跃' : '已暂停'}</span></td>
      <td>
        <button class="btn btn-sm" data-toggle="${item.id}">${item.status === 'active' ? '暂停' : '恢复'}</button>
        <button class="btn btn-sm btn-danger" data-del="${item.id}">删除</button>
      </td>
    `;
    tbody.appendChild(tr);
  }

  const chart = document.getElementById('categoryChart');
  chart.innerHTML = '';
  const entries = Object.entries(summary.byCategory).sort((a, b) => b[1] - a[1]);
  const total = summary.monthlyTotal || 1;
  for (const [cat, val] of entries) {
    const pct = Math.round((val / total) * 100);
    const row = document.createElement('div');
    row.className = 'bar-row';
    row.innerHTML = `
      <div class="bar-top"><span>${escapeHtml(cat)}</span><strong>$${val.toFixed(2)} (${pct}%)</strong></div>
      <div class="bar-track"><div class="bar-fill" style="width:${pct}%"></div></div>
    `;
    chart.appendChild(row);
  }
}

function escapeHtml(str) {
  return String(str).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
}

document.getElementById('subTableBody').addEventListener('click', (e) => {
  const toggleId = e.target.getAttribute('data-toggle');
  const delId = e.target.getAttribute('data-del');
  if (toggleId) {
    items = items.map((i) => (i.id === toggleId ? { ...i, status: i.status === 'active' ? 'paused' : 'active' } : i));
    saveItems();
    render();
  } else if (delId) {
    items = items.filter((i) => i.id !== delId);
    saveItems();
    render();
  }
});

document.getElementById('subForm').addEventListener('submit', (e) => {
  e.preventDefault();
  items.unshift({
    id: 'sub-' + Date.now(),
    name: document.getElementById('fName').value.trim(),
    category: document.getElementById('fCategory').value,
    amount: Number(document.getElementById('fAmount').value),
    cycle: document.getElementById('fCycle').value,
    next_renewal: document.getElementById('fDate').value,
    status: 'active',
  });
  saveItems();
  e.target.reset();
  render();
});

document.getElementById('cycleFilter').addEventListener('change', render);
document.getElementById('statusFilter').addEventListener('change', render);

document.getElementById('exportCsvBtn').addEventListener('click', () => {
  const blob = new Blob([window.SubLogic.toCSV(items)], { type: 'text/csv;charset=utf-8;' });
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = 'subscriptions-export.csv';
  a.click();
});

document.getElementById('csvFileInput').addEventListener('change', (e) => {
  const file = e.target.files[0];
  if (!file) return;
  const reader = new FileReader();
  reader.onload = () => {
    const parsed = window.SubLogic.parseCSV(String(reader.result || ''));
    if (parsed.length) {
      items = parsed;
      saveItems();
      render();
    }
  };
  reader.readAsText(file);
});

document.getElementById('loadSampleBtn').addEventListener('click', async () => {
  const res = await fetch('./sample-subscriptions.csv');
  const text = await res.text();
  const parsed = window.SubLogic.parseCSV(text);
  if (parsed.length) {
    items = parsed;
    saveItems();
    render();
  }
});

render();
