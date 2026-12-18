class Email {
    boolean valid(String text) {
        return text.contains("@")
            && text.contains(".");
    }
}
