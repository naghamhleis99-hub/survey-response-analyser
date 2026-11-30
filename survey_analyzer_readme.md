# Survey Analyzer & Feedback Management System

An interactive, object-oriented Python command-line application designed to conduct surveys, analyze free-text feedback, perform automated keyword extraction, categorize topics and subtopics, and compute sentiment scores—all without external machine learning dependencies.

---

## Features

* **Interactive Survey Engine:** Conducts multi-turn surveys with dynamic follow-up questions triggered by user sentiment and keyword responses (up to 4 follow-up rounds).
* **Rule-Based Sentiment Analysis:** Evaluates text polarity using a customizable dictionary of scored words/phrases, handling negations and contrastive conjunctions (e.g., *"but"*).
* **Multi-Domain Topic & Subtopic Classification:** Automatically classifies responses across 20+ domains (including University, Food, Service, Technology, Travel, Jobs, and Sports) and drills down into specific subtopics.
* **Persistent Storage:** Saves and loads survey records, answers, and analytical breakdowns cleanly in JSON format.
* **Aggregated Summary Reports:** Computes overall averages, sentiment distributions (Positive, Neutral, Negative), and identifies highest-rated ("liked the most") and lowest-rated ("disliked the most") areas.
* **Targeted Search:** Query past survey data by keyword or topic across all recorded responses.

---

## Project Structure & Architecture

The script follows a clean, modular, object-oriented design:

* `Answer`: Represents an individual survey response, storing its text, question source, sentiment score, matched topic/subtopic, and diagnostic reasoning.
* `Analyzer`: Parses raw text, cleans and normalizes strings, strips filler phrases, counts keywords, and computes sentiment scores against a loaded word bank.
* `SurveyRecord`: Manages a collection of answers tied to a specific respondent, calculating aggregate scores and topic breakdowns.
* `Survey`: Handles the interactive CLI prompt loop, managing dynamic follow-ups based on user feedback.
* `SurveyBook`: Acts as the central database manager handling record additions, searches, summary generation, and JSON file persistence (`surveys.json`).

---

## Getting Started

### Prerequisites

* Python 3.6 or higher.
* A word bank file (`word_bank.txt`) located in the same directory, containing scored phrases formatted as `phrase|score` (e.g., `delicious|1.5`).

### Running the Application

Execute the script from your terminal:

```bash
python survey_analyzer_full.py
```

### Main Menu Options

1. **Take a Survey:** Answer interactive prompts and receive immediate sentiment and topic breakdowns.
2. **Analyze a Review:** Test the sentiment engine instantly on any independent piece of text.
3. **View Saved Surveys:** Browse previous survey submissions by ID.
4. **Search by Topic/Word:** Filter responses across all saved surveys for specific keywords (e.g., `food`, `waiter`, `exam`, `bug`).
5. **Show Summary Report:** View high-level metrics, total sentiment averages, and top-performing/failing categories.
6. **Save / Load Surveys:** Persist data to or restore data from `surveys.json`.

---

## Example Usage

```text
--------------------------------------------------
SURVEY  (type 'no' or 'nothing' to skip a question)
--------------------------------------------------

How was your experience?
> The food was absolutely delicious and the service was super friendly!

What else would you like to tell us?
> no

Thank you for taking the survey!
```

---

## License

This project is open-source and available under the [MIT License](LICENSE).