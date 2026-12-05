def clean(text):
    stripped = text.strip().replace("  ", " ")
    lowered = stripped.lower()
    return lowered
