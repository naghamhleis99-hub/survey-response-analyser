from data import WORD_BANK_FILE
from analyzer import Analyzer
from survey import Survey


def main():
    print("=" * 50)
    print("SURVEY ANALYZER")
    print("=" * 50)
    print("Loading the word bank...")
    try:
        analyzer = Analyzer(WORD_BANK_FILE)
    except FileNotFoundError:
        print(f"Error: put {WORD_BANK_FILE} in the same folder as this program.")
        return
    print(len(analyzer.word_scores), "phrases loaded.")

    while True:
        print("\n1. Take the survey")
        print("2. Exit")
        choice = input("Choose an option (1-2): ").strip()
        if choice == "1":
            survey = Survey(analyzer)
            survey.run()
            if len(survey.answers) == 0:
                print("No answers were given, nothing to analyze.")
            else:
                survey.show_results()
        elif choice == "2":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, please type 1 or 2.")


main()
