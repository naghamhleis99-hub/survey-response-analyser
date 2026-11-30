import json
import os


FOLDER = os.path.dirname(os.path.abspath(__file__))
WORD_BANK_FILE = os.path.join(FOLDER, "word_bank.txt")
SAVE_FILE = os.path.join(FOLDER, "surveys.json")

NO_TOPIC = "UNDECIDED"
GENERAL = "GENERAL"
MAX_FOLLOW_UPS = 4

FIRST_QUESTION = "How was your experience?"
ADD_QUESTION = "What else would you like to tell us?"

STOP_ANSWERS = ["no", "nope", "nothing", "none", "nah", "no thanks",
                "thats it", "that is it", "nothing else", "no thank you"]

GENERIC_QUESTIONS = [
    "How was your experience?",
    "What else would you like to tell us?",
    "Could you explain a bit more?",
    "Sorry to hear that. What could have been better?",
    "Glad to hear it! What did you like the most?",
    "What were your complaints exactly?",
    "What would you suggest we improve?",
    "Why would or wouldn't you recommend it to others?",
]

FILLER_PHRASES = [
    "at the end of the day", "end of the day", "in the end", "at the end",
    "most of the time", "all the time", "from time to time", "at the same time",
    "had a good time", "had a great time", "had a bad time", "good time",
    "great time", "bad time", "waste of time", "hard to explain",
    "can not explain", "cannot explain", "not sure how to explain",
    "kind of", "sort of", "i mean", "you know", "to be honest",
    "mixed feelings", "mixed feeling", "and stuff", "stuff like that",
    "things like that", "like that", "or whatever", "or something",
    "i guess", "not really", "a bit", "a little", "in general", "overall",
    "no problem", "no problems", "not a problem", "no issue", "no issues",
    "no complaints", "nothing special", "it was fun", "was fun", "so much fun",
    "had fun", "makes sense", "make sense", "worth it", "a pass", "pass",
    "for real", "the point", "on point", "too long", "so long",
]

TOPICS = {
    "UNIVERSITY": {
        GENERAL: ["uni", "university", "college", "school", "semester", "student",
                  "degree", "education", "faculty", "lau", "aub", "lu", "usj", "campus"],
        "PROFESSORS": ["professor", "prof", "doctor", "dr", "instructor", "teacher",
                       "lecturer", "ta", "teaching", "taught", "lecturing"],
        "EXAMS & GRADES": ["exam", "midterm", "final", "quiz", "test", "grade", "gpa",
                           "mark", "curve", "grading", "graded", "cheating", "failed",
                           "passed"],
        "COURSES & WORKLOAD": ["course", "class", "lecture", "syllabus", "slide",
                               "credit", "major", "elective", "subject", "workload",
                               "homework", "assignment", "project", "lab", "deadline"],
        "CAMPUS LIFE": ["library", "dorm", "cafeteria", "classroom", "club", "event",
                        "friend", "activity"],
        "ADMINISTRATION": ["registration", "register", "registrar", "tuition", "fee",
                           "scholarship", "aid", "advisor", "office", "portal",
                           "schedule", "admission", "transcript"],
    },
    "FOOD": {
        GENERAL: ["food", "restaurant", "cafe", "meal", "eat", "ate", "dish", "menu",
                  "chef", "breakfast", "lunch", "dinner", "pizza", "burger", "chicken",
                  "meat", "rice", "pasta", "sandwich", "shawarma", "manakish", "hummus",
                  "falafel", "sushi", "fries", "salad", "bread"],
        "TASTE": ["taste", "tasty", "tasted", "delicious", "flavor", "bland", "salty",
                  "spicy", "sour", "cooked", "overcooked", "undercooked", "raw", "burnt",
                  "fresh", "stale", "yummy", "disgusting", "seasoned"],
        "PORTIONS": ["portion", "tiny", "huge", "hungry", "filling"],
        "DRINKS": ["coffee", "tea", "drink", "juice", "water", "soda", "smoothie",
                   "latte", "espresso", "lemonade", "shake"],
        "DESSERTS": ["dessert", "cake", "ice", "cream", "chocolate", "cookie", "sweet",
                     "crepe", "kunafa", "brownie"],
        "HYGIENE": ["hair", "fly", "cockroach", "poisoning", "sick", "hygiene",
                    "unhygienic", "vomit"],
    },
    "SERVICE": {
        GENERAL: ["service", "staff", "employee", "customer", "waiter", "waitress",
                  "cashier", "receptionist", "worker"],
        "ATTITUDE": ["rude", "polite", "friendly", "attitude", "respectful",
                     "disrespectful", "welcoming", "smile", "smiled", "kind", "helpful",
                     "unhelpful"],
        "WAITING TIME": ["wait", "waited", "waiting", "forever", "minute", "queue"],
        "COMPLAINTS": ["complaint", "complain", "complained", "manager", "problem",
                       "issue", "solved", "ignored", "apology", "apologized"],
    },
    "PRICE": {
        GENERAL: ["price", "cost", "money", "pay", "paid", "bill", "dollar", "lira",
                  "budget"],
        "EXPENSIVE": ["expensive", "overpriced", "pricey", "ripoff", "costly", "scam"],
        "VALUE FOR MONEY": ["cheap", "affordable", "worth", "value", "deal", "discount",
                            "offer", "sale", "bargain", "reasonable"],
        "FEES & CHARGES": ["fee", "tax", "charge", "charged", "extra", "hidden", "tip",
                           "commission"],
    },
    "DELIVERY": {
        GENERAL: ["delivery", "delivered", "order", "ordered", "toters", "talabat"],
        "SPEED": ["late", "fast", "slow", "arrived", "delayed", "delay", "early"],
        "DRIVER": ["driver", "courier", "rider"],
        "PACKAGING": ["package", "packaging", "box", "bag", "spilled", "damaged",
                      "sealed", "cold", "leaked"],
        "WRONG ORDER": ["missing", "forgot", "incorrect"],
    },
    "PLACE": {
        GENERAL: ["place", "location", "spot", "shop", "branch"],
        "CLEANLINESS": ["clean", "dirty", "smell", "smelly", "messy", "bathroom",
                        "toilet", "dust", "dusty", "stain"],
        "ATMOSPHERE": ["atmosphere", "vibe", "ambiance", "music", "decor", "cozy",
                       "noisy", "quiet", "loud", "lighting", "aesthetic"],
        "SEATING & SPACE": ["seat", "table", "chair", "crowded", "spacious", "space",
                            "packed", "outdoor", "terrace", "indoor"],
        "PARKING & ACCESS": ["parking", "access", "located", "entrance", "valet"],
    },
    "HOTEL": {
        GENERAL: ["hotel", "resort", "airbnb", "stayed", "chalet", "hostel"],
        "ROOMS": ["room", "bed", "pillow", "shower", "towel", "ac", "balcony", "suite",
                  "mattress"],
        "RECEPTION & BOOKING": ["reception", "checkin", "checkout", "booking", "booked",
                                "reservation", "key"],
        "FACILITIES": ["pool", "spa", "elevator", "beach", "buffet", "facility"],
        "HOUSEKEEPING": ["housekeeping", "cleaning", "sheet", "cleaned", "maid"],
    },
    "TECHNOLOGY": {
        GENERAL: ["device", "tech", "gadget", "electronic"],
        "PHONES": ["phone", "iphone", "samsung", "android", "smartphone", "mobile",
                   "camera"],
        "LAPTOPS & PCS": ["laptop", "computer", "pc", "keyboard", "mouse", "monitor",
                          "macbook", "printer", "tablet", "ipad"],
        "BATTERY & CHARGING": ["battery", "charge", "charger", "charging", "dies",
                               "drain", "drains", "power"],
        "SOFTWARE & APPS": ["app", "software", "update", "bug", "crash", "crashes", "lag",
                            "laggy", "website", "login", "feature", "version", "install",
                            "glitch"],
        "INTERNET": ["internet", "wifi", "connection", "signal", "network", "router",
                     "ogero", "touch", "alfa"],
    },
    "CLOTHING": {
        GENERAL: ["clothes", "clothing", "outfit", "wear", "shirt", "dress", "pant",
                  "jean", "jacket", "hoodie"],
        "FIT & SIZE": ["size", "fit", "fits", "tight", "loose"],
        "MATERIAL & QUALITY": ["material", "fabric", "cotton", "quality", "soft", "thin",
                               "thick", "itchy", "ripped", "torn"],
        "STYLE": ["color", "design", "style", "pattern", "cute", "ugly", "trendy"],
        "SHOES": ["shoe", "sneaker", "boot", "heel", "sandal"],
    },
    "MOVIES & SHOWS": {
        GENERAL: ["movie", "film", "series", "show", "cinema", "netflix", "episode",
                  "season", "watched", "watch"],
        "ACTING": ["actor", "actress", "acting", "cast", "performance", "character",
                   "role"],
        "STORY": ["plot", "story", "ending", "twist", "script", "scene", "predictable"],
        "VISUALS & SOUND": ["effect", "cgi", "visual", "soundtrack", "cinematography",
                            "sound", "animation"],
    },
    "MUSIC": {
        GENERAL: ["music", "song", "album", "artist", "band", "singer", "rapper",
                  "spotify", "playlist"],
        "VOCALS": ["voice", "vocal", "singing", "sing", "sings"],
        "LYRICS": ["lyric", "lyrics"],
        "BEAT & PRODUCTION": ["beat", "production", "melody", "guitar", "drum", "bass",
                              "instrumental"],
        "CONCERTS": ["concert", "stage", "crowd", "ticket", "festival"],
    },
    "BOOKS": {
        GENERAL: ["book", "novel", "author", "read", "reading", "writer"],
        "STORY & CHARACTERS": ["plot", "story", "character", "ending", "twist"],
        "WRITING STYLE": ["writing", "style", "chapter", "page", "written", "language",
                          "description"],
    },
    "GAMES": {
        GENERAL: ["game", "gaming", "gamer", "playstation", "ps", "xbox", "nintendo",
                  "console", "steam"],
        "GAMEPLAY": ["gameplay", "level", "mission", "control", "mechanic", "difficulty",
                     "addictive"],
        "GRAPHICS": ["graphics", "visual", "fps", "resolution", "realistic"],
        "ONLINE & MULTIPLAYER": ["multiplayer", "online", "server", "lag", "matchmaking",
                                 "player", "cheater", "hacker"],
    },
    "TRAVEL": {
        GENERAL: ["trip", "travel", "traveled", "vacation", "holiday", "abroad"],
        "FLIGHTS": ["flight", "airline", "plane", "airport", "pilot", "luggage",
                    "baggage", "boarding", "mea"],
        "TOURS & GUIDES": ["tour", "guide", "excursion", "itinerary", "sightseeing",
                           "hike", "hiking"],
        "DESTINATIONS": ["beach", "city", "country", "mountain", "village", "view",
                         "visit", "visited", "island"],
    },
    "TRANSPORT": {
        GENERAL: ["transport", "transportation", "ride", "commute"],
        "TAXI & UBER": ["taxi", "uber", "cab", "bolt"],
        "BUS & VAN": ["bus", "van", "stop", "route"],
        "TRAFFIC & ROADS": ["traffic", "road", "highway", "jam", "pothole", "accident"],
        "CARS": ["car", "engine", "mechanic", "gas", "fuel", "tire", "garage"],
    },
    "HEALTH": {
        GENERAL: ["health", "medical", "healthcare"],
        "DOCTORS": ["doctor", "dr", "physician", "dentist", "specialist", "diagnosis",
                    "checkup"],
        "HOSPITALS & CLINICS": ["hospital", "clinic", "emergency", "er", "nurse",
                                "appointment", "patient", "surgery", "treatment"],
        "PHARMACY": ["pharmacy", "medicine", "pill", "prescription", "pharmacist"],
        "GYM & FITNESS": ["gym", "trainer", "workout", "equipment", "machine",
                          "membership", "fitness", "coach"],
    },
    "SHOPPING": {
        GENERAL: ["shop", "store", "mall", "shopping", "bought", "buy", "purchase",
                  "purchased", "supermarket", "market"],
        "ONLINE SHOPPING": ["online", "website", "amazon", "shein", "cart", "checkout",
                            "shipping", "shipped", "tracking", "aliexpress"],
        "RETURNS & REFUNDS": ["return", "returned", "refund", "exchange", "warranty",
                              "receipt"],
        "PRODUCTS & STOCK": ["product", "item", "stock", "available", "brand", "variety",
                             "selection"],
    },
    "JOB": {
        GENERAL: ["job", "company", "career", "workplace"],
        "MANAGEMENT": ["boss", "manager", "supervisor", "management", "hr"],
        "SALARY": ["salary", "pay", "paid", "raise", "bonus", "wage", "underpaid"],
        "COWORKERS": ["coworker", "colleague", "team", "teammate"],
        "HOURS": ["hour", "shift", "overtime", "schedule", "weekend", "remote",
                  "vacation"],
        "HIRING": ["interview", "hired", "hiring", "application", "internship",
                   "recruiter", "applied"],
    },
    "SPORTS": {
        GENERAL: ["sport", "match", "team", "player", "league", "season"],
        "FOOTBALL": ["football", "soccer", "goal", "penalty", "fifa", "striker",
                     "goalkeeper"],
        "BASKETBALL": ["basketball", "nba", "court", "dunk", "hoop"],
        "REFEREE": ["referee", "ref", "var", "foul", "card", "offside"],
        "FANS & STADIUM": ["stadium", "fan", "crowd", "ticket", "seat"],
    },
}

QUESTION_RULES = [
    [["complaint", "complain", "complained", "problem", "issue"],
     "What were your complaints exactly?"],
    [["suggestion", "suggest", "improve", "improvement", "change"],
     "What would you suggest we improve?"],
    [["recommend", "recommended"],
     "Why would or wouldn't you recommend it to others?"],
    [["rude", "staff", "waiter", "employee", "service", "attitude"],
     "How were you treated by the staff?"],
    [["wait", "waited", "waiting", "late", "slow", "delay", "delayed"],
     "How long did you have to wait?"],
    [["price", "expensive", "cheap", "money", "cost", "overpriced", "worth"],
     "What do you think about the prices?"],
    [["dirty", "clean", "smell", "messy"],
     "How clean was the place?"],
    [["food", "taste", "meal", "dish", "delicious", "bland"],
     "Which dish did you try and how did it taste?"],
    [["delivery", "order", "driver"],
     "How was the delivery and the condition of your order?"],
    [["professor", "doctor", "teacher", "instructor", "prof"],
     "How do the professors explain the material?"],
    [["exam", "grade", "gpa", "midterm", "final", "quiz"],
     "Are the exams fair compared to what is taught?"],
    [["course", "class", "homework", "assignment", "workload", "project"],
     "How heavy is the workload in your courses?"],
    [["uni", "university", "college", "campus"],
     "What do you like or dislike the most about your university?"],
    [["room", "hotel", "bed"],
     "How comfortable was your room?"],
    [["app", "website", "phone", "laptop", "bug", "crash"],
     "What problems did you face with the device or app?"],
]


def clean_text(text):
    text = text.lower()
    text = text.replace("can't", "can not")
    text = text.replace("won't", "will not")
    text = text.replace("n't", " not")

    text = text.replace("'", "")

    letters = ""
    for char in text:
        if char.isalpha():
            letters = letters + char
        else:
            letters = letters + " "

    words = []
    for word in letters.split():
        if word in ["dont", "didnt", "doesnt", "isnt", "wasnt", "werent", "arent"]:
            words.append(word[:-2])
            words.append("not")
        else:
            words.append(word)
    return words


def show_score(number):
    number = round(number, 1)
    if number >= 0:
        return "+" + str(number)
    return str(number)


def get_label(score):
    if score > 0.5:
        return "POSITIVE"
    elif score < -0.5:
        return "NEGATIVE"
    else:
        return "NEUTRAL"


def best_and_worst(topic_scores, no_topic):
    best = ""
    worst = ""
    for name in topic_scores:
        if name.startswith(no_topic):
            continue
        if best == "" or topic_scores[name] > topic_scores[best]:
            best = name
        if worst == "" or topic_scores[name] < topic_scores[worst]:
            worst = name

    if best != "" and topic_scores[best] <= 0.5:
        best = ""
    if worst != "" and topic_scores[worst] >= -0.5:
        worst = ""
    return best, worst


class Answer:
    def __init__(self, question, text, score, topic, subtopic, reasons):
        self.question = question
        self.text = text
        self.score = score
        self.topic = topic
        self.subtopic = subtopic
        self.reasons = reasons

    def get_label(self):
        return get_label(self.score)

    def topic_name(self):
        return self.topic + " > " + self.subtopic

    def is_about(self, word):
        word = word.strip().lower()
        if word == "":
            return False
        if word in self.topic.lower() or word in self.subtopic.lower():
            return True
        if word in clean_text(self.text):
            return True
        return False

    def to_dict(self):
        return {"question": self.question, "text": self.text, "score": self.score,
                "topic": self.topic, "subtopic": self.subtopic, "reasons": self.reasons}


class Analyzer:
    def __init__(self, filename):
        self.scores = {}
        file = open(filename, "r", encoding="utf-8")
        for line in file:
            parts = line.strip().split("|")
            if len(parts) == 2:
                self.scores[parts[0]] = float(parts[1])
        file.close()

    def has_keyword(self, word, keywords):
        if word in keywords:
            return True
        if word.endswith("es") and word[:-2] in keywords:
            return True
        if word.endswith("s") and word[:-1] in keywords:
            return True
        return False

    def count_keywords(self, words, keywords):
        found = []
        for word in words:
            if self.has_keyword(word, keywords) and word not in found:
                found.append(word)
        return found

    def find_topic(self, words):
        text = " " + " ".join(words) + " "
        for phrase in FILLER_PHRASES:
            text = text.replace(" " + phrase + " ", " ")
        words = text.split()

        best_topic = NO_TOPIC
        best_found = []
        for topic in TOPICS:
            all_keywords = []
            for subtopic in TOPICS[topic]:
                all_keywords = all_keywords + TOPICS[topic][subtopic]
            found = self.count_keywords(words, all_keywords)
            if len(found) > len(best_found):
                best_topic = topic
                best_found = found

        if best_topic == NO_TOPIC:
            return NO_TOPIC, GENERAL, []

        best_subtopic = GENERAL
        best_count = 0
        for subtopic in TOPICS[best_topic]:
            if subtopic != GENERAL:
                found = self.count_keywords(words, TOPICS[best_topic][subtopic])
                if len(found) > best_count:
                    best_subtopic = subtopic
                    best_count = len(found)

        return best_topic, best_subtopic, best_found

    def score_text(self, words):
        total = 0.0
        reasons = []
        i = 0
        while i < len(words):
            if words[i] == "but":
                total = total / 2
                reasons.append("'but' found: the part after it counts more")
                i = i + 1
                continue

            step = 1
            for size in [4, 3, 2, 1]:
                phrase = " ".join(words[i:i + size])
                if i + size <= len(words) and phrase in self.scores:
                    score = self.scores[phrase]
                    total = total + score
                    if score != 0:
                        reasons.append("'" + phrase + "' gives " + show_score(score))
                    step = size
                    break
            i = i + step
        return total, reasons

    def analyze(self, text, question):
        words = clean_text(text)
        reasons = []

        topic, subtopic, keywords = self.find_topic(words)
        if len(keywords) > 0:
            reasons.append("Topic detected from: " + ", ".join(keywords))
        elif question not in GENERIC_QUESTIONS:
            topic, subtopic, keywords = self.find_topic(clean_text(question))
            reasons.append("No topic words in the answer, topic taken from the question")
        else:
            reasons.append("No topic words found, so the topic could not be decided")

        total, score_reasons = self.score_text(words)
        reasons = reasons + score_reasons

        label = get_label(total)
        if label == "POSITIVE":
            reasons.append("The person sounds HAPPY (total " + show_score(total) + ")")
        elif label == "NEGATIVE":
            reasons.append("The person sounds UNHAPPY (total " + show_score(total) + ")")
        else:
            reasons.append("The person sounds NEUTRAL (total " + show_score(total) + ")")

        return Answer(question, text, total, topic, subtopic, reasons)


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
