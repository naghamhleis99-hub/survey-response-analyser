from word_lists import FIRST_QUESTION, ADD_QUESTION, STOP_ANSWERS, MAX_FOLLOW_UPS, QUESTION_RULES, GENERAL
from text_tools import clean_text


class Survey:
    def __init__(self, analyzer, record):
        self.analyzer = analyzer
        self.record = record

    def ask(self, question):
        answer = input("\n" + question + "\n> ").strip()
        while answer == "":
            print("Please write an answer.")
            answer = input("> ").strip()
        return answer

    def ask_yes_no(self, question):
        answer = input("\n" + question + " (y/n): ").strip().lower()
        while answer not in ["y", "yes", "n", "no"]:
            answer = input("Please type y or n: ").strip().lower()
        return answer == "y" or answer == "yes"

    def is_stop_answer(self, text):
        return " ".join(clean_text(text)) in STOP_ANSWERS

    def next_question(self, result, asked):
        words = clean_text(result.text)

        for rule in QUESTION_RULES:
            keywords = rule[0]
            question = rule[1]
            if question not in asked and len(self.analyzer.count_keywords(words, keywords)) > 0:
                return question

        if result.subtopic != GENERAL:
            question = "Can you tell us more about the " + result.subtopic.lower() + "?"
            if question not in asked:
                return question

        label = result.get_label()
        if label == "NEGATIVE":
            question = "Sorry to hear that. What could have been better?"
        elif label == "POSITIVE":
            question = "Glad to hear it! What did you like the most?"
        else:
            question = "Could you explain a bit more?"
        if question not in asked:
            return question
        return ""

    def run_round(self, question):
        asked = []
        while question != "" and len(asked) <= MAX_FOLLOW_UPS:
            asked.append(question)
            text = self.ask(question)
            if self.is_stop_answer(text):
                break
            result = self.analyzer.analyze(text, question)
            self.record.add_answer(result)
            question = self.next_question(result, asked)

    def run(self):
        print("\n" + "-" * 50)
        print("SURVEY  (type 'no' or 'nothing' to skip a question)")
        print("-" * 50)
        self.run_round(FIRST_QUESTION)
        while self.ask_yes_no("Would you like to add anything?"):
            self.run_round(ADD_QUESTION)
        print("\nThank you for taking the survey!")
        return self.record
