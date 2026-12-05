class Message {
    String suffix = "!";
    String prefix = "Hi";
    String format(String name) {
        return prefix + name + suffix;
    }
}
