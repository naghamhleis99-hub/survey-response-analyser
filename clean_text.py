def clean_text(text):
    text = text.lower()
    text = text.replace("can't", "can not")
    text = text.replace("won't", "will not")
    text = text.replace("n't", " not")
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
