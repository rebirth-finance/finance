// S02 only supersedes S01 for school visits from the effective day.
function limit(group, date) {
  if (typeof date !== 'string' || !/^\d{4}-\d{2}-\d{2}$/.test(date) ||
      date.startsWith('0000-') || !Number.isFinite(Date.parse(date)) ||
      new Date(date).toISOString().slice(0, 10) !== date) return null;
  return group === 'school' && date >= '2027-01-01' ? 5 : 3;
}
