class Account {
    int balance = 0;
    void deposit(int amount) {
        if (amount < 0) return;
        balance += amount;
    }
}
