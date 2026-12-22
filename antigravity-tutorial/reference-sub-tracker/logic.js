// Pure calculation & CSV utilities for SubTracker (zero dependencies)
(function (root, factory) {
  if (typeof module === 'object' && module.exports) {
    module.exports = factory();
  } else {
    root.SubLogic = factory();
  }
})(typeof self !== 'undefined' ? self : this, function () {
  function toMonthly(item) {
    const amt = Number(item.amount) || 0;
    return item.cycle === 'yearly' ? amt / 12 : amt;
  }

  function toYearly(item) {
    const amt = Number(item.amount) || 0;
    return item.cycle === 'yearly' ? amt : amt * 12;
  }

  function summarize(items, todayStr) {
    const active = items.filter((i) => i.status !== 'paused');
    const monthlyTotal = active.reduce((s, i) => s + toMonthly(i), 0);
    const yearlyTotal = active.reduce((s, i) => s + toYearly(i), 0);

    const byCategory = {};
    for (const item of active) {
      const cat = item.category || '其他';
      byCategory[cat] = (byCategory[cat] || 0) + toMonthly(item);
    }

    const baseDate = todayStr ? new Date(todayStr + 'T00:00:00Z') : new Date();
    const upcoming = active
      .filter((item) => {
        if (!item.next_renewal) return false;
        const d = new Date(item.next_renewal + 'T00:00:00Z');
        const diffDays = Math.ceil((d - baseDate) / 86400000);
        return diffDays >= 0 && diffDays <= 7;
      })
      .sort((a, b) => a.next_renewal.localeCompare(b.next_renewal));

    return {
      activeCount: active.length,
      pausedCount: items.length - active.length,
      monthlyTotal: Number(monthlyTotal.toFixed(2)),
      yearlyTotal: Number(yearlyTotal.toFixed(2)),
      byCategory,
      upcoming,
    };
  }

  function parseCSV(text) {
    const lines = text.trim().split(/\r?\n/).filter(Boolean);
    if (lines.length < 2) return [];
    const headers = lines[0].split(',').map((h) => h.trim());
    return lines.slice(1).map((line, idx) => {
      const cols = line.split(',').map((c) => c.trim());
      const obj = { id: 'csv-' + (idx + 1) };
      headers.forEach((h, i) => {
        obj[h] = cols[i] ?? '';
      });
      obj.amount = Number(obj.amount) || 0;
      obj.cycle = obj.cycle === 'yearly' ? 'yearly' : 'monthly';
      obj.status = obj.status === 'paused' ? 'paused' : 'active';
      return obj;
    });
  }

  function toCSV(items) {
    const header = 'name,category,amount,cycle,next_renewal,status';
    const rows = items.map((i) =>
      [i.name, i.category, Number(i.amount).toFixed(2), i.cycle, i.next_renewal, i.status]
        .map((v) => String(v ?? '').replace(/,/g, ' '))
        .join(',')
    );
    return [header, ...rows].join('\n');
  }

  return { toMonthly, toYearly, summarize, parseCSV, toCSV };
});
