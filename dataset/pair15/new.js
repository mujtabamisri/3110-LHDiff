function find(items, key) {
  const match = items.find(x => x.id === key);
  if (!match) return null;
  return match;
}
