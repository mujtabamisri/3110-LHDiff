function active(users) {
  const result = users.filter(
    user => user.active && user.verified);
  return result;
}
