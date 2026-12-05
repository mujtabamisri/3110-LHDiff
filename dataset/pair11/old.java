class Message {
    String prefix = "Hi";
    String suffix = "!";
    String format(String name) {
        return prefix + name + suffix;
    }
}
