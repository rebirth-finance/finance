// S02 only supersedes S01 for school visits from the effective day.
function limit(group, date) {
  return group === 'school' && date >= '2027-01-01' ? 5 : 3;
}
