import json

from answer import Answer
from survey_record import SurveyRecord
from word_lists import NO_TOPIC
from text_tools import best_and_worst


class SurveyBook:
    def __init__(self, filename):
        self.filename = filename
        self.records = {}

    def next_id(self):
        biggest = 0
        for survey_id in self.records:
            if survey_id > biggest:
                biggest = survey_id
        return biggest + 1

    def add_record(self, record):
        if len(record.answers) == 0:
            return False, "The survey has no answers, so it was not added."
        if record.survey_id in self.records:
            return False, "A survey with ID " + str(record.survey_id) + " already exists."
        self.records[record.survey_id] = record
        return True, "Survey " + str(record.survey_id) + " was added."

    def summary(self):
        result = {"surveys": len(self.records), "answers": 0,
                  "POSITIVE": 0, "NEUTRAL": 0, "NEGATIVE": 0,
                  "total": 0.0, "average": 0.0, "topics": {},
                  "best": "", "worst": ""}

        for survey_id in self.records:
            record = self.records[survey_id]
            label = record.get_label()
            result[label] = result[label] + 1

            for answer in record.answers:
                result["answers"] = result["answers"] + 1
                result["total"] = result["total"] + answer.score
                name = answer.topic_name()
                if name not in result["topics"]:
                    result["topics"][name] = 0.0
                result["topics"][name] = result["topics"][name] + answer.score

        if result["answers"] > 0:
            result["average"] = result["total"] / result["answers"]
        result["best"], result["worst"] = best_and_worst(result["topics"], NO_TOPIC)
        return result

    def save(self):
        if len(self.records) == 0:
            return False, "There are no surveys to save. The file was not changed."
        data = []
        for survey_id in self.records:
            data.append(self.records[survey_id].to_dict())
        file = open(self.filename, "w", encoding="utf-8")
        json.dump(data, file, indent=2)
        file.close()
        return True, str(len(data)) + " survey(s) saved to " + self.filename + "."

    def load(self):
        try:
            file = open(self.filename, "r", encoding="utf-8")
        except FileNotFoundError:
            return False, "The file " + self.filename + " was not found. Nothing was loaded."

        try:
            data = json.load(file)
        except json.JSONDecodeError:
            file.close()
            return False, "The file " + self.filename + " is damaged. Nothing was loaded."
        file.close()

        if type(data) != list:
            return False, "The file " + self.filename + " has the wrong format. Nothing was loaded."

        new_records = {}
        skipped = 0
        for item in data:
            if not self.is_valid_item(item) or item["id"] in new_records:
                skipped = skipped + 1
                continue
            record = SurveyRecord(item["id"], item["name"])
            for a in item["answers"]:
                answer = Answer(a["question"], a["text"], float(a["score"]),
                                a["topic"], a["subtopic"], a["reasons"])
                record.add_answer(answer)
            new_records[record.survey_id] = record

        self.records = new_records
        message = str(len(new_records)) + " survey(s) loaded from " + self.filename + "."
        if skipped > 0:
            message = message + " " + str(skipped) + " bad or duplicate record(s) skipped."
        return True, message

    def is_valid_item(self, item):
        if type(item) != dict:
            return False
        for key in ["id", "name", "answers"]:
            if key not in item:
                return False
        if type(item["id"]) != int or item["id"] <= 0 or type(item["answers"]) != list:
            return False
        for a in item["answers"]:
            if type(a) != dict:
                return False
            for key in ["question", "text", "score", "topic", "subtopic", "reasons"]:
                if key not in a:
                    return False
        return True

    def find_record(self, text):
        text = text.strip()
        if not text.isdigit():
            return None, "Please type a whole positive number for the ID."
        survey_id = int(text)
        if survey_id not in self.records:
            return None, "There is no survey with ID " + str(survey_id) + "."
        return self.records[survey_id], ""

    def search_by_topic(self, word):
        matches = []
        for survey_id in self.records:
            record = self.records[survey_id]
            for answer in record.answers:
                if answer.is_about(word):
                    matches.append([survey_id, record.name, answer])
        return matches
