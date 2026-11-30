from word_lists import NO_TOPIC
from text_tools import get_label, best_and_worst


class SurveyRecord:
    def __init__(self, survey_id, name):
        self.survey_id = survey_id
        self.name = name
        self.answers = []

    def add_answer(self, answer):
        if answer.text.strip() == "":
            return False
        self.answers.append(answer)
        return True

    def total_score(self):
        total = 0.0
        for answer in self.answers:
            total = total + answer.score
        return total

    def get_label(self):
        return get_label(self.total_score())

    def topic_scores(self):
        scores = {}
        for answer in self.answers:
            name = answer.topic_name()
            if name not in scores:
                scores[name] = 0.0
            scores[name] = scores[name] + answer.score
        return scores

    def best_and_worst_topic(self):
        return best_and_worst(self.topic_scores(), NO_TOPIC)

    def to_dict(self):
        answers = []
        for answer in self.answers:
            answers.append(answer.to_dict())
        return {"id": self.survey_id, "name": self.name, "answers": answers}
