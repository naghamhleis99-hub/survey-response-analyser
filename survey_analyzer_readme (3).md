# Survey Analyzer & Feedback Management System

An interactive, modular, object-oriented Python command-line application designed to conduct surveys, analyze free-text feedback, perform automated keyword extraction, categorize topics and subtopics, and compute sentiment scores—all without external machine learning dependencies.

---

## Features

* **Interactive Survey Engine:** Conducts multi-turn surveys with dynamic follow-up questions triggered by user sentiment and keyword responses (up to 4 follow-up rounds).
* **Rule-Based Sentiment Analysis:** Evaluates text polarity using a customizable dictionary of scored words/phrases, handling negations and contrastive conjunctions (e.g., *"but"*).
* **Multi-Domain Topic & Subtopic Classification:** Automatically classifies responses across 20+ domains (including University, Food, Service, Technology, Travel, Jobs, and Sports) and drills down into specific subtopics.
* **Persistent Storage:** Saves and loads survey records, answers, and analytical breakdowns cleanly in JSON format.
* **Aggregated Summary Reports:** Computes overall averages, sentiment distributions (Positive, Neutral, Negative), and identifies highest-rated ("liked the most") and lowest-rated ("disliked the most") areas.
* **Targeted Search:** Query past survey data by keyword or topic across all recorded responses.
* **Automated Unit Testing:** Includes a comprehensive built-in test suite (`tests.py`) verifying core functionality, edge cases, and file persistence.

---

## Project Structure & Architecture

The application is structured into clean, modular components:

* `main.py`: The entry point containing the main interactive CLI menu loop and presentation functions.
* `analyzer.py`: Houses the `Analyzer` class responsible for text parsing, topic/subtopic detection, and rule-based sentiment scoring.
* `survey.py`: Manages the survey rounds, dynamic follow-up logic, and user input handling.
* `survey_book.py`: Acts as the central database manager handling record collections, file persistence (`surveys.json`), and summary reports.
* `survey_record.py`: Represents an individual respondent's collection of answers and computes aggregate scores and topic breakdowns.
* `answer.py`: Represents an individual survey response, storing text, question source, sentiment score, matched topic/subtopic, and diagnostic reasoning.
* `text_tools.py`: Utility functions for string cleaning, text normalization, score formatting, and sentiment labeling.
* `word_lists.py`: Stores comprehensive domain lexicons (`TOPICS`), question rules, stop answers, filler phrases, and file paths.
* `tests.py`: Comprehensive test runner covering sentiment parsing, regex/negation fixes, data validation, and JSON save/load cycles.

---

## Getting Started

### Prerequisites

* Python 3.6 or higher.
* A word bank file (`word_bank.txt`) located in the same directory, containing scored phrases formatted as `phrase|score` (e.g., `delicious|1.5`).

### Running the Application

Execute the application from your terminal by running the main module:

```bash
python main.py
```

### Running the Test Suite

To run the automated tests and verify system integrity:

```bash
python tests.py
```

### Main Menu Options

1. **Take a Survey:** Answer interactive prompts and receive immediate sentiment and topic breakdowns.
2. **Analyze a Review:** Test the sentiment engine instantly on any independent piece of text.
3. **View Saved Surveys:** Browse previous survey submissions by ID.
4. **Search by Topic/Word:** Filter responses across all saved surveys for specific keywords (e.g., `food`, `waiter`, `exam`, `bug`).
5. **Show Summary Report:** View high-level metrics, total sentiment averages, and top-performing/failing categories.
6. **Save / Load Surveys:** Persist data to or restore data from `surveys.json`.

---

## Acknowledgments & Development Note

This project was built through a collaborative, guided process. **Claude** was utilized to assist with:
* Designing and structuring the comprehensive domain lexicons and grammar/text processing rules.
* Troubleshooting and refactoring complex code components during the modularization process.
* Guiding the overall architecture, testing framework, and implementation of the Python codebase.

---

## License

This project is open-source and available under the [MIT License](LICENSE).