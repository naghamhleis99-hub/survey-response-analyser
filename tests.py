import os

from answer import Answer
from analyzer import Analyzer
from survey_record import SurveyRecord
from survey import Survey
from survey_book import SurveyBook
from text_tools import get_label
from word_lists import WORD_BANK_FILE, FIRST_QUESTION, MAX_FOLLOW_UPS

TEMP_FILE = "test_temp.json"
results = []


def check(number, name, expected, actual):
    passed = expected == actual
    results.append(passed)
    status = "PASS" if passed else "FAIL"
    print("T" + str(number) + " [" + status + "] " + name)
    print("     expected: " + str(expected))
    print("     actual:   " + str(actual))


def make_record(analyzer, survey_id, name, texts):
    record = SurveyRecord(survey_id, name)
    for text in texts:
        record.add_answer(analyzer.analyze(text, FIRST_QUESTION))
    return record


def remove_temp():
    if os.path.exists(TEMP_FILE):
        os.remove(TEMP_FILE)


print("Loading the word bank...")
analyzer = Analyzer(WORD_BANK_FILE)
print()


a = analyzer.analyze("The food was very delicious", FIRST_QUESTION)
check(1, "Valid review is positive with the right topic",
      ["POSITIVE", "FOOD > TASTE"], [a.get_label(), a.topic_name()])

a = analyzer.analyze("the coffee was not good but the staff were very friendly", FIRST_QUESTION)
check(2, "'but' halves the first part, 'not good' is negative",
      ["POSITIVE", 2.5], [a.get_label(), round(a.score, 1)])

a = analyzer.analyze("it was okay i guess", FIRST_QUESTION)
check(3, "Answer with no topic words gives UNDECIDED",
      "UNDECIDED > GENERAL", a.topic_name())

book = SurveyBook(TEMP_FILE)
book.add_record(make_record(analyzer, 1, "Rami", ["The food was delicious but the waiter was rude"]))
book.add_record(make_record(analyzer, 2, "Lea", ["The hotel room was clean"]))
check(4, "Search finds matching answers and returns nothing for an unknown word",
      [1, 0], [len(book.search_by_topic("hotel")), len(book.search_by_topic("zzz"))])

record1, message1 = book.find_record("abc")
record2, message2 = book.find_record("99")
check(5, "Invalid ID and unknown ID are rejected",
      [None, "Please type a whole positive number for the ID.",
       None, "There is no survey with ID 99."],
      [record1, message1, record2, message2])


survey = Survey(analyzer, SurveyRecord(1, "Test"))
a = analyzer.analyze("the waiter was so rude", FIRST_QUESTION)
check(6, "Follow-up question is chosen from the answer's keywords",
      "How were you treated by the staff?", survey.next_question(a, [FIRST_QUESTION]))

check(7, "Stop answers are recognised (bug fix for \"that's it\")",
      [True, True, False],
      [survey.is_stop_answer("That's it"), survey.is_stop_answer("nothing"),
       survey.is_stop_answer("the food was good")])


survey = Survey(analyzer, SurveyRecord(1, "Test"))
asked_count = [0]


def fake_ask(question):
    asked_count[0] = asked_count[0] + 1
    return "the food was good but the waiter was rude and the price was expensive"


survey.ask = fake_ask
survey.run_round(FIRST_QUESTION)
check(8, "Exact limit: one round never asks more than " + str(MAX_FOLLOW_UPS + 1) + " questions",
      MAX_FOLLOW_UPS + 1, asked_count[0])

record = make_record(analyzer, 1, "Maya", ["I love the hotel room", "the pool was amazing"])
check(9, "Record total and topic scores are calculated from all answers",
      [round(record.answers[0].score + record.answers[1].score, 1), 2],
      [round(record.total_score(), 1), len(record.topic_scores())])


check(10, "Exact limit of the labels: 0.5 is NEUTRAL, 0.6 is POSITIVE, -0.5 is NEUTRAL",
      ["NEUTRAL", "POSITIVE", "NEUTRAL"], [get_label(0.5), get_label(0.6), get_label(-0.5)])

book = SurveyBook(TEMP_FILE)
book.add_record(make_record(analyzer, 1, "Rami", ["The food was delicious"]))
added1, message1 = book.add_record(SurveyRecord(2, "Empty"))
added2, message2 = book.add_record(make_record(analyzer, 1, "Copy", ["The food was bad"]))
check(11, "Empty survey and duplicate ID are rejected and records stay the same",
      [False, False, 1, "Rami"], [added1, added2, len(book.records), book.records[1].name])

remove_temp()
empty_book = SurveyBook(TEMP_FILE)
info = empty_book.summary()
saved, message = empty_book.save()
check(12, "No records: summary is empty and save is rejected without creating a file",
      [0, 0.0, False, False], [info["surveys"], info["average"], saved, os.path.exists(TEMP_FILE)])

remove_temp()
book = SurveyBook(TEMP_FILE)
book.add_record(make_record(analyzer, 1, "Rami", ["The food was delicious"]))
loaded, message = book.load()
check(13, "Missing file: message shown and records are not changed",
      [False, "The file test_temp.json was not found. Nothing was loaded.", 1],
      [loaded, message, len(book.records)])

book = SurveyBook(TEMP_FILE)
book.add_record(make_record(analyzer, 1, "Rami", ["The food was delicious", "the waiter was very rude"]))
book.add_record(make_record(analyzer, 2, "Lea", ["The hotel room was clean"]))
book.save()
new_book = SurveyBook(TEMP_FILE)
loaded, message = new_book.load()
first = new_book.records[1]
check(14, "Save then Load recreates the same SurveyRecord and Answer objects",
      [True, 2, 2, True, round(book.records[1].total_score(), 1)],
      [loaded, len(new_book.records), len(first.answers), isinstance(first.answers[0], Answer),
       round(first.total_score(), 1)])

file = open(TEMP_FILE, "w")
file.write("this is not json")
file.close()
loaded, message = new_book.load()
check(15, "Damaged file is rejected and records are not changed",
      [False, 2], [loaded, len(new_book.records)])

remove_temp()

print()
print(str(results.count(True)) + " of " + str(len(results)) + " tests passed.")
