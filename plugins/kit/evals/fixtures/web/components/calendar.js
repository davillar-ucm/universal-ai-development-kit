const HOLIDAYS = new Set(["2026-01-01", "2026-05-01", "2026-12-25"]);

export function isClosed(day) {
  const weekday = new Date(`${day}T12:00:00`).getDay();
  return weekday === 0 || weekday === 6 || HOLIDAYS.has(day);
}
