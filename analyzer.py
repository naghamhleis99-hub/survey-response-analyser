from word_lists import TOPICS, FILLER_PHRASES, GENERIC_QUESTIONS, NO_TOPIC, GENERAL
from text_tools import clean_text, show_score, get_label
from answer import Answer


class Analyzer:
    def __init__(self, filename):
        self.scores = {}
        file = open(filename, "r", encoding="utf-8")
        for line in file:
            parts = line.strip().split("|")
            if len(parts) == 2:
                self.scores[parts[0]] = float(parts[1])
        file.close()

    def has_keyword(self, word, keywords):
        if word in keywords:
            return True
        if word.endswith("es") and word[:-2] in keywords:
            return True
        if word.endswith("s") and word[:-1] in keywords:
            return True
        return False

    def count_keywords(self, words, keywords):
        found = []
        for word in words:
            if self.has_keyword(word, keywords) and word not in found:
                found.append(word)
        return found

    def find_topic(self, words):
        text = " " + " ".join(words) + " "
        for phrase in FILLER_PHRASES:
            text = text.replace(" " + phrase + " ", " ")
        words = text.split()

        best_topic = NO_TOPIC
        best_found = []
        for topic in TOPICS:
            all_keywords = []
            for subtopic in TOPICS[topic]:
                all_keywords = all_keywords + TOPICS[topic][subtopic]
            found = self.count_keywords(words, all_keywords)
            if len(found) > len(best_found):
                best_topic = topic
                best_found = found

        if best_topic == NO_TOPIC:
            return NO_TOPIC, GENERAL, []

        best_subtopic = GENERAL
        best_count = 0
        for subtopic in TOPICS[best_topic]:
            if subtopic != GENERAL:
                found = self.count_keywords(words, TOPICS[best_topic][subtopic])
                if len(found) > best_count:
                    best_subtopic = subtopic
                    best_count = len(found)

        return best_topic, best_subtopic, best_found

    def score_text(self, words):
        total = 0.0
        reasons = []
        i = 0
        while i < len(words):
            if words[i] == "but":
                total = total / 2
                reasons.append("'but' found: the part after it counts more")
                i = i + 1
                continue

            step = 1
            for size in [4, 3, 2, 1]:
                phrase = " ".join(words[i:i + size])
                if i + size <= len(words) and phrase in self.scores:
                    score = self.scores[phrase]
                    total = total + score
                    if score != 0:
                        reasons.append("'" + phrase + "' gives " + show_score(score))
                    step = size
                    break
            i = i + step
        return total, reasons

    def analyze(self, text, question):
        words = clean_text(text)
        reasons = []

        topic, subtopic, keywords = self.find_topic(words)
        if len(keywords) > 0:
            reasons.append("Topic detected from: " + ", ".join(keywords))
        elif question not in GENERIC_QUESTIONS:
            topic, subtopic, keywords = self.find_topic(clean_text(question))
            reasons.append("No topic words in the answer, topic taken from the question")
        else:
            reasons.append("No topic words found, so the topic could not be decided")

        total, score_reasons = self.score_text(words)
        reasons = reasons + score_reasons

        label = get_label(total)
        if label == "POSITIVE":
            reasons.append("The person sounds HAPPY (total " + show_score(total) + ")")
        elif label == "NEGATIVE":
            reasons.append("The person sounds UNHAPPY (total " + show_score(total) + ")")
        else:
            reasons.append("The person sounds NEUTRAL (total " + show_score(total) + ")")

        return Answer(question, text, total, topic, subtopic, reasons)
