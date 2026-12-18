function score(wins, losses) {
  const points = wins * 3
    - losses;
  return points;
}
