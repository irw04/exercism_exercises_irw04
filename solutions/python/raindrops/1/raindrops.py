def convert(number):
    num = int(number)
    sound = ""

    if num % 3 == 0:
        sound = sound + "Pling"
    if num % 5 == 0:
        sound = sound + "Plang"
    if num % 7 == 0:
        sound = sound + "Plong"
    if sound == "":
        return str(number)
    return sound