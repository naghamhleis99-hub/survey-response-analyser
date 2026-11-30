from word_lists import WORD_BANK_FILE, SAVE_FILE, FIRST_QUESTION
from text_tools import show_score
from analyzer import Analyzer
from survey_record import SurveyRecord
from survey import Survey
from survey_book import SurveyBook


def print_answer(answer):
    print("    Topic: " + answer.topic_name())
    print("    Result: " + answer.get_label() + " (" + show_score(answer.score) + ")")
    for reason in answer.reasons:
        print("      - " + reason)


def print_record(record):
    print("\n" + "=" * 50)
    print("SURVEY " + str(record.survey_id) + " - " + record.name)
    print("=" * 50)
    number = 1
    for answer in record.answers:
        print("\nQ" + str(number) + ": " + answer.question)
        print("A:  " + answer.text)
        print_answer(answer)
        number = number + 1
    print("\nOVERALL SURVEY RESULT: " + record.get_label()
          + " (total " + show_score(record.total_score()) + ")")
    print("Topics mentioned:")
    scores = record.topic_scores()
    for name in scores:
        print("  - " + name + " (" + show_score(scores[name]) + ")")
    best, worst = record.best_and_worst_topic()
    if best != "":
        print("Liked the most:    " + best)
    if worst != "":
        print("Disliked the most: " + worst)


def take_survey(analyzer, book):
    name = input("\nYour name: ").strip()
    while name == "":
        print("The name can not be empty.")
        name = input("Your name: ").strip()
    record = SurveyRecord(book.next_id(), name)
    survey = Survey(analyzer, record)
    survey.run()
    added, message = book.add_record(record)
    print(message)
    if added:
        print_record(record)


def analyze_review(analyzer):
    text = input("\nType the review to analyze:\n> ").strip()
    if text == "":
        print("The review is empty, nothing to analyze.")
        return
    answer = analyzer.analyze(text, FIRST_QUESTION)
    print("\nRESULT: " + answer.get_label() + " (" + show_score(answer.score) + ")")
    print_answer(answer)


def view_survey(book):
    if len(book.records) == 0:
        print("There are no surveys yet. Take a survey or load the file first.")
        return
    print("\nSaved surveys:")
    for survey_id in book.records:
        record = book.records[survey_id]
        print("  " + str(survey_id) + ". " + record.name + " - " + record.get_label()
              + " (" + str(len(record.answers)) + " answers)")
    record, message = book.find_record(input("Type the survey ID: "))
    if record is None:
        print(message)
    else:
        print_record(record)


def search_topic(book):
    if len(book.records) == 0:
        print("There are no surveys yet. Take a survey or load the file first.")
        return
    word = input("\nType a topic or word to search for (e.g. food, service, hotel, rude): ").strip()
    if word == "":
        print("The search word can not be empty.")
        return
    matches = book.search_by_topic(word)
    if len(matches) == 0:
        print("No answers found about '" + word + "'.")
        return
    print("\n" + str(len(matches)) + " answer(s) found about '" + word + "':")
    for match in matches:
        answer = match[2]
        print("\n[Survey " + str(match[0]) + " - " + match[1] + "] " + answer.text)
        print("    " + answer.topic_name() + " | " + answer.get_label()
              + " (" + show_score(answer.score) + ")")


def show_summary(book):
    info = book.summary()
    if info["surveys"] == 0:
        print("There are no surveys yet. Take a survey or load the file first.")
        return
    print("\n" + "=" * 50)
    print("SUMMARY REPORT")
    print("=" * 50)
    print("Surveys:  " + str(info["surveys"]))
    print("Answers:  " + str(info["answers"]))
    print("Positive surveys: " + str(info["POSITIVE"]))
    print("Neutral surveys:  " + str(info["NEUTRAL"]))
    print("Negative surveys: " + str(info["NEGATIVE"]))
    print("Average score per answer: " + show_score(info["average"]))
    print("Score by topic:")
    for name in info["topics"]:
        print("  - " + name + " (" + show_score(info["topics"][name]) + ")")
    if info["best"] != "":
        print("Best topic overall:  " + info["best"])
    if info["worst"] != "":
        print("Worst topic overall: " + info["worst"])


def main():
    print("=" * 50)
    print("SURVEY ANALYZER")
    print("=" * 50)
    print("Loading the word bank...")
    try:
        analyzer = Analyzer(WORD_BANK_FILE)
    except FileNotFoundError:
        print("Error: word_bank.txt was not found. It must be here: " + WORD_BANK_FILE)
        return
    print(len(analyzer.scores), "phrases loaded.")

    book = SurveyBook(SAVE_FILE)
    choice = ""
    while choice != "8":
        print("\n----------- MENU -----------")
        print("1. Take a new survey")
        print("2. Analyze a single review")
        print("3. View a saved survey")
        print("4. Search answers by topic")
        print("5. Show summary report")
        print("6. Save surveys to file")
        print("7. Load surveys from file")
        print("8. Exit")
        choice = input("Choose an option (1-8): ").strip()
        if choice == "1":
            take_survey(analyzer, book)
        elif choice == "2":
            analyze_review(analyzer)
        elif choice == "3":
            view_survey(book)
        elif choice == "4":
            search_topic(book)
        elif choice == "5":
            show_summary(book)
        elif choice == "6":
            saved, message = book.save()
            print(message)
        elif choice == "7":
            loaded, message = book.load()
            print(message)
        elif choice == "8":
            print("Goodbye!")
        else:
            print("Invalid choice, please type a number from 1 to 8.")


if __name__ == "__main__":
    main()
