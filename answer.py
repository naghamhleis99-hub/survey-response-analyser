from text_tools import clean_text, get_label


class Answer:
    def __init__(self, question, text, score, topic, subtopic, reasons):
        self.question = question
        self.text = text
        self.score = score
        self.topic = topic
        self.subtopic = subtopic
        self.reasons = reasons

    def get_label(self):
        return get_label(self.score)

    def topic_name(self):
        return self.topic + " > " + self.subtopic

    def is_about(self, word):
        word = word.strip().lower()
        if word == "":
            return False
        if word in self.topic.lower() or word in self.subtopic.lower():
            return True
        if word in clean_text(self.text):
            return True
        return False

    def to_dict(self):
        return {"question": self.question, "text": self.text, "score": self.score,
                "topic": self.topic, "subtopic": self.subtopic, "reasons": self.reasons}
