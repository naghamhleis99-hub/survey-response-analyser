from data import NO_TOPIC, GENERAL, GENERIC_QUESTIONS, FILLER_PHRASES, TOPICS
from clean_text import clean_text
from show_score import show_score
from get_label import get_label


class Analyzer:

    def __init__(self, filename):
        self.word_scores = {}
        f = open(filename, 'r', encoding='utf-8')
        for line in f:
            parts = line.strip().split('|')
            if len(parts) == 2:
                self.word_scores[parts[0]] = float(parts[1])
        f.close()

    def is_keyword(self, w, keyword_list):
        if w in keyword_list:
            return True
        if w.endswith('es') and w[:-2] in keyword_list:
            return True
        if w.endswith('s') and w[:-1] in keyword_list:
            return True
        return False

    def matching_words(self, word_list, keyword_list):
        matches = []
        for w in word_list:
            if self.is_keyword(w, keyword_list) and w not in matches:
                matches.append(w)
        return matches

    def remove_fillers(self, word_list):
        sentence = ' ' + ' '.join(word_list) + ' '
        for phrase in FILLER_PHRASES:
            sentence = sentence.replace(' ' + phrase + ' ', ' ')
        return sentence.split()

    def find_topic(self, word_list):
        word_list = self.remove_fillers(word_list)

        topic_result = NO_TOPIC
        topic_matches = []
        for t in TOPICS:
            keyword_list = []
            for sub in TOPICS[t]:
                keyword_list += TOPICS[t][sub]
            matches = self.matching_words(word_list, keyword_list)
            if len(matches) > len(topic_matches):
                topic_result = t
                topic_matches = matches

        if topic_result == NO_TOPIC:
            return NO_TOPIC, GENERAL, []

        sub_result = GENERAL
        max_count = 0
        for sub in TOPICS[topic_result]:
            if sub == GENERAL:
                continue
            matches = self.matching_words(word_list, TOPICS[topic_result][sub])
            if len(matches) > max_count:
                sub_result = sub
                max_count = len(matches)

        return topic_result, sub_result, topic_matches

    def calculate_score(self, word_list, reasons):
        total = 0.0
        idx = 0
        while idx < len(word_list):
            if word_list[idx] == 'but':
                total = total / 2
                reasons.append("'but' found: the part after it counts more")
                idx += 1
                continue
            jump = 1
            for n in [4, 3, 2, 1]:
                phrase = ' '.join(word_list[idx:idx + n])
                if idx + n <= len(word_list) and phrase in self.word_scores:
                    value = self.word_scores[phrase]
                    total += value
                    if value != 0:
                        reasons.append("'" + phrase + "' gives " + show_score(value))
                    jump = n
                    break
            idx += jump
        return total

    def analyze(self, text, question):
        word_list = clean_text(text)
        reasons = []

        topic, subtopic, found = self.find_topic(word_list)
        if len(found) > 0:
            reasons.append('Topic detected from: ' + ', '.join(found))
        elif question not in GENERIC_QUESTIONS:
            topic, subtopic, found = self.find_topic(clean_text(question))
            reasons.append('No topic words in the answer, topic taken from the question')
        else:
            reasons.append('No topic words found, so the topic could not be decided')

        total = self.calculate_score(word_list, reasons)
        label = get_label(total)
        if label == 'POSITIVE':
            mood = 'HAPPY'
        elif label == 'NEGATIVE':
            mood = 'UNHAPPY'
        else:
            mood = 'NEUTRAL'
        reasons.append('The person sounds ' + mood + ' (total ' + show_score(total) + ')')

        result = {}
        result['question'] = question
        result['text'] = text
        result['label'] = label
        result['score'] = total
        result['topic'] = topic
        result['subtopic'] = subtopic
        result['reasons'] = reasons
        return result
