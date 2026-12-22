const assert = require('assert');
const fs = require('fs');
const path = require('path');
const { toMonthly, toYearly, summarize, parseCSV, toCSV } = require('./logic');

const csvText = fs.readFileSync(path.join(__dirname, 'sample-subscriptions.csv'), 'utf8');
const items = parseCSV(csvText);

assert.strictEqual(items.length, 8, 'Should parse 8 rows from sample-subscriptions.csv');

const summary = summarize(items, '2026-12-18');
assert.strictEqual(summary.activeCount, 7, 'Should count 7 active subscriptions');
assert.strictEqual(summary.pausedCount, 1, 'Should count 1 paused subscription');
// Active monthly: 19.99 + 9.99 + 13.99 + 16.99 + (120/12=10) + (14.99/12=1.2491667) + 49 = 121.2091667 -> 121.21
assert.strictEqual(summary.monthlyTotal, 121.21, `Expected monthlyTotal 121.21, got ${summary.monthlyTotal}`);
// Active yearly: (19.99+9.99+13.99+16.99+49)*12 + 120 + 14.99 = 109.96*12 + 134.99 = 1319.52 + 134.99 = 1454.51
assert.strictEqual(summary.yearlyTotal, 1454.51, `Expected yearlyTotal 1454.51, got ${summary.yearlyTotal}`);
// Upcoming within 7 days of 2026-12-18 (2026-12-18 to 2026-12-25): YouTube Premium (12-21), Google AI Pro (12-22), Domain Renewal (12-24), iCloud+ 2TB (12-25)
assert.strictEqual(summary.upcoming.length, 4, `Expected 4 upcoming renewals, got ${summary.upcoming.length}`);
assert.strictEqual(summary.upcoming[0].name, 'YouTube Premium');

const roundTrip = parseCSV(toCSV(items));
assert.strictEqual(roundTrip.length, items.length, 'CSV export/re-import round-trip length mismatch');

console.log('ALL TESTS PASSED:', {
  activeCount: summary.activeCount,
  pausedCount: summary.pausedCount,
  monthlyTotal: summary.monthlyTotal,
  yearlyTotal: summary.yearlyTotal,
  upcomingNames: summary.upcoming.map((u) => `${u.name} (${u.next_renewal})`),
});
