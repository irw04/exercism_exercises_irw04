def response(hey_bob):
    text = hey_bob.strip()
    yelling = text.isupper()
    question = text.endswith("?")
    if not text:
        return "Fine. Be that way!"
    if yelling and question:
        return "Calm down, I know what I'm doing!"
    elif yelling:
        return "Whoa, chill out!"
    elif question:
        return "Sure."
    return "Whatever."