class Inventory {
    int stock = 20;
    int reserved = 6;
    int available() {
        return stock - reserved;
    }
}
