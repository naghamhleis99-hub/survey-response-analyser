# Survey Analyzer

A console-based Python program that runs a short feedback survey, reads each answer, and decides whether it is **positive**, **neutral**, or **negative**. It also works out what the answer is about (food, service, university, delivery, …) and explains why it reached its decision.

Built for **CSC 243: Introduction to Object-Oriented Programming** at LAU.

> No machine learning and no AI libraries. Everything is rule-based Python: classes, dictionaries, lists, and loops, plus a large word bank file.

---

## Features

- **Interactive survey.** Asks *"How was your experience?"* and then up to 4 follow-up questions that depend on what the user wrote.
- **Sentiment scoring.** Each answer gets a numeric score and a label (positive / neutral / negative).
- **Topic detection.** Sorts each answer into a topic and subtopic, for example `FOOD > TASTE` or `SERVICE > WAITING TIME`.
- **Explanations.** Every answer keeps a list of the reasons behind its score.
- **Smart follow-ups.** Keywords in an answer decide the next question. For example, "the waiter was rude" leads to *"How were you treated by the staff?"*
- **Best and worst topic.** For each survey, the program shows which topic scored highest and lowest.
- **Search.** Checks whether an answer is about a given word, using its topic, subtopic, or text.
- **Save / Load.** Surveys are saved to and loaded from `surveys.json`.

---

## Supported Topics

| Topic | Subtopics |
|---|---|
| University | Professors, Exams & Grades, Courses & Workload, Campus Life, Administration |
| Food | Taste, Portions, Drinks, Desserts, Hygiene |
| Service | Attitude, Waiting Time, Complaints |
| Price | Expensive, Value for Money, Fees & Charges |
| Delivery | Speed, Driver, Packaging, Wrong Order |
| Place | Cleanliness, Atmosphere, Seating & Space, Parking & Access |
| Hotel | Rooms, Reception & Booking, Facilities, Housekeeping |
| Technology | Phones, Laptops & PCs, Battery & Charging, Software & Apps, Internet |
| Clothing | Fit & Size, Material & Quality, Style, Shoes |
| Movies & Shows | Acting, Story, Visuals & Sound |
| Music | Vocals, Lyrics, Beat & Production, Concerts |
| Books | Story & Characters, Writing Style |
| Games | Gameplay, Graphics, Online & Multiplayer |
| Travel | Flights, Tours & Guides, Destinations |
| Transport | Taxi & Uber, Bus & Van, Traffic & Roads, Cars |
| Health | Doctors, Hospitals & Clinics, Pharmacy, Gym & Fitness |
| Shopping | Online Shopping, Returns & Refunds, Products & Stock |
| Job | Management, Salary, Coworkers, Hours, Hiring |
| Sports | Football, Basketball, Referee, Fans & Stadium |

If an answer doesn't match any topic, it is marked `UNDECIDED`.

---

## Project Structure

```
.
├── main.py            # Entry point: menu and survey loop
├── answer.py          # Answer class: one question + reply, score, topic, reasons
├── survey_record.py   # SurveyRecord class: one full survey and its answers
├── text_tools.py      # Helpers: clean_text, get_label, best_and_worst
├── word_lists.py      # Constants: topics, questions, stop answers, filler phrases
├── word_bank.txt      # Large word list used for scoring
└── surveys.json       # Saved surveys (created automatically)
```

### Main Classes

**`Answer`** stores one response.
- Attributes: `question`, `text`, `score`, `topic`, `subtopic`, `reasons`
- Methods: `get_label()`, `topic_name()`, `is_about(word)`, `to_dict()`

**`SurveyRecord`** stores one person's full survey.
- Attributes: `survey_id`, `name`, `answers`
- Methods: `add_answer(answer)` (rejects empty answers), `total_score()`, `get_label()`, `topic_scores()`, `best_and_worst_topic()`, `to_dict()`

---

## How It Works

1. The user enters their name and answers the first question.
2. The text is cleaned. Filler phrases like *"to be honest"* or *"at the end of the day"* are ignored so they don't affect the score.
3. Words are checked against `word_bank.txt` to build a score, and each match is recorded as a reason.
4. Keywords from `TOPICS` decide the topic and subtopic.
5. `QUESTION_RULES` picks the next follow-up question. If no rule matches, a generic question is asked.
6. The survey ends after 4 follow-ups, or earlier if the user replies with a stop answer like *"no"*, *"nothing else"*, or *"that's it"*.
7. The program prints the overall label, the score for each topic, and the best and worst topics.

---

## Getting Started

### Requirements
- Python 3.x
- No external packages; only the standard library is used.

### Run
```bash
git clone https://github.com/<your-username>/<repo-name>.git
cd <repo-name>
python main.py
```

Keep `word_bank.txt` in the same folder as the code. File paths are built relative to `word_lists.py`.

---

## Example

```
How was your experience?
> The food was delicious but the waiter was really rude.

What were your complaints exactly?
> We waited forever and nobody apologized.

How long did you have to wait?
> nothing else

Overall: NEGATIVE
Best topic:  FOOD > TASTE
Worst topic: SERVICE > ATTITUDE
```

---

## Team

- Hala
- _Teammate 2_
- _Teammate 3_

CSC 243 · Lebanese American University · Fall 2026
