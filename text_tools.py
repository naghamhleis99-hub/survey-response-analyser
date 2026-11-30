def clean_text(text):
    text = text.lower()
    text = text.replace("can't", "can not")
    text = text.replace("won't", "will not")
    text = text.replace("n't", " not")

    text = text.replace("'", "")

    letters = ""
    for char in text:
        if char.isalpha():
            letters = letters + char
        else:
            letters = letters + " "

    words = []
    for word in letters.split():
        if word in ["dont", "didnt", "doesnt", "isnt", "wasnt", "werent", "arent"]:
            words.append(word[:-2])
            words.append("not")
        else:
            words.append(word)
    return words


def show_score(number):
    number = round(number, 1)
    if number >= 0:
        return "+" + str(number)
    return str(number)


def get_label(score):
    if score > 0.5:
        return "POSITIVE"
    elif score < -0.5:
        return "NEGATIVE"
    else:
        return "NEUTRAL"


def best_and_worst(topic_scores, no_topic):
    best = ""
    worst = ""
    for name in topic_scores:
        if name.startswith(no_topic):
            continue
        if best == "" or topic_scores[name] > topic_scores[best]:
            best = name
        if worst == "" or topic_scores[name] < topic_scores[worst]:
            worst = name

    if best != "" and topic_scores[best] <= 0.5:
        best = ""
    if worst != "" and topic_scores[worst] >= -0.5:
        worst = ""
    return best, worst
