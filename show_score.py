def show_score(number):
    number = round(number, 1)
    if number >= 0:
        return "+" + str(number)
    return str(number)
