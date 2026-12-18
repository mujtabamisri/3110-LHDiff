class Inventory {
    int stock = 20;
    int reserved = 4;
    int available() {
        return stock - reserved;
    }
}
