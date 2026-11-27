"""
SURVEY ANALYZER - CSC 243 Project
=================================
A small survey that asks questions one after the other. The NEXT question
depends on the LAST answer: if the person writes "good but I have a few
complaints", the word "complaints" makes the next question
"What were your complaints exactly?".
Every answer is analyzed: its topic and subtopic are detected automatically
(for example  UNIVERSITY > EXAMS & GRADES) and it is labeled POSITIVE,
NEGATIVE or NEUTRAL with an explanation. At the end the analysis and the
statistics (sorted by topic) are shown.

How it works (no AI, only normal Python code):
  1. WordBank: opens word_bank.txt (1,066,835 lines "phrase|score") and keeps
     every combination of about 365 root words in a dictionary
     ("good", "not good", "very good", "not very good", ...).
  2. TopicDetector: topics -> subtopics -> keywords.
        step 1: the TOPIC with the most keywords in the answer wins
        step 2: inside it, the SUBTOPIC with the most keywords wins
     A tie goes to the keyword that appears first.
  3. Review: one analyzed answer (text, label, score, topic, reasons).
  4. ReviewAnalyzer: cleans the text, adds the scores of the longest
     combinations it finds, handles "but".
  5. ReviewHistory: saves/loads all answers to reviews_history.txt.
  6. QuestionBank: chooses the next question:
        a keyword rule  ->  a question about the subtopic  ->  a question
        based on the feeling (positive / negative / neutral)
  7. Survey: asks the questions, stops a round after 4 follow-ups or when
     the person answers "no"/"nothing", then asks "Would you like to add
     anything? (y/n)" and repeats if the answer is y.
  8. App: the menu, the results and the statistics.
"""

import os

HISTORY_FILE = "reviews_history.txt"
WORD_BANK_FILE = "word_bank.txt"
NO_TOPIC = "OTHER"          # used when no keyword is found
GENERAL = "GENERAL"         # subtopic used when only general words are found


# =====================================================================
# CLASS 1: WordBank  - opens word_bank.txt and keeps it in a dictionary
# =====================================================================
class WordBank:
    def __init__(self, filename):
        self.filename = filename
        self.scores = {}              # phrase -> score
        self.skipped_lines = 0
        self.load_file()

    def load_file(self):
        """Open the text file and read every line 'phrase|score'."""
        file = open(self.filename, "r", encoding="utf-8")
        for line in file:
            parts = line.strip().split("|")
            if len(parts) != 2:            # badly written line -> skip it
                self.skipped_lines += 1
                continue
            try:
                self.scores[parts[0]] = float(parts[1])
            except ValueError:             # score is not a number -> skip it
                self.skipped_lines += 1
        file.close()

    def get_score(self, phrase):
        return self.scores.get(phrase)        # None if the phrase is unknown

    def size(self):
        return len(self.scores)


# =====================================================================
# CLASS 2: TopicDetector  - finds the topic and subtopic using keywords
# =====================================================================
class TopicDetector:
    def __init__(self):
        # topic -> { subtopic -> list of keywords }
        # Write keywords in lowercase and singular ("exams" finds "exam").
        # The GENERAL list holds broad words: they help choose the topic,
        # but they do not choose a subtopic.
        self.topics = {
            "UNIVERSITY": {
                GENERAL: ["uni", "university", "college", "school", "semester",
                          "student", "degree", "education", "faculty", "lau",
                          "aub", "lu", "usj", "campus"],
                "PROFESSORS": ["professor", "prof", "doctor", "dr", "instructor",
                               "teacher", "lecturer", "ta", "teaching", "explain",
                               "explains", "explained", "explanation", "taught"],
                "EXAMS & GRADES": ["exam", "midterm", "final", "quiz", "test",
                                   "grade", "gpa", "mark", "curve", "grading",
                                   "graded", "cheating", "fail", "failed", "pass",
                                   "passed"],
                "COURSES & WORKLOAD": ["course", "class", "lecture", "syllabus",
                                       "slide", "credit", "major", "elective",
                                       "subject", "workload", "homework",
                                       "assignment", "project", "lab", "deadline"],
                "CAMPUS LIFE": ["library", "dorm", "cafeteria", "classroom",
                                "club", "event", "friend", "activity"],
                "ADMINISTRATION": ["registration", "register", "registrar",
                                   "tuition", "fee", "scholarship", "aid",
                                   "advisor", "office", "portal", "schedule",
                                   "admission", "transcript"],
            },
            "FOOD": {
                GENERAL: ["food", "restaurant", "cafe", "meal", "eat", "ate",
                          "dish", "menu", "chef", "breakfast", "lunch", "dinner",
                          "pizza", "burger", "chicken", "meat", "rice", "pasta",
                          "sandwich", "shawarma", "manakish", "hummus",
                          "falafel", "sushi", "fries", "salad", "bread"],
                "TASTE": ["taste", "tasty", "tasted", "delicious", "flavor",
                          "bland", "salty", "spicy", "sour", "cooked",
                          "overcooked", "undercooked", "raw", "burnt", "fresh",
                          "stale", "yummy", "disgusting", "seasoned"],
                "PORTIONS": ["portion", "amount", "tiny", "huge", "enough",
                             "full", "hungry", "filling"],
                "DRINKS": ["coffee", "tea", "drink", "juice", "water", "soda",
                           "smoothie", "latte", "espresso", "lemonade", "shake"],
                "DESSERTS": ["dessert", "cake", "ice", "cream", "chocolate",
                             "cookie", "sweet", "crepe", "kunafa", "brownie"],
                "HYGIENE": ["hair", "fly", "cockroach", "poisoning", "sick",
                            "hygiene", "unhygienic", "vomit"],
            },
            "SERVICE": {
                GENERAL: ["service", "staff", "employee", "customer", "waiter",
                          "waitress", "cashier", "receptionist", "worker"],
                "ATTITUDE": ["rude", "polite", "friendly", "attitude",
                             "respectful", "disrespectful", "welcoming", "smile",
                             "smiled", "kind", "mean", "helpful", "unhelpful"],
                "WAITING TIME": ["wait", "waited", "waiting", "forever",
                                 "minute", "hour", "quick", "queue", "line"],
                "COMPLAINTS": ["complaint", "complain", "complained", "manager",
                               "problem", "issue", "solved", "ignored",
                               "apology", "apologized", "sorry"],
            },
            "PRICE": {
                GENERAL: ["price", "cost", "money", "pay", "paid", "bill",
                          "dollar", "lira", "budget"],
                "EXPENSIVE": ["expensive", "overpriced", "pricey", "ripoff",
                              "costly", "scam"],
                "VALUE FOR MONEY": ["cheap", "affordable", "worth", "value",
                                    "deal", "discount", "offer", "sale",
                                    "bargain", "reasonable"],
                "FEES & CHARGES": ["fee", "tax", "charge", "charged", "extra",
                                   "hidden", "tip", "commission"],
            },
            "DELIVERY": {
                GENERAL: ["delivery", "delivered", "order", "ordered", "toters",
                          "talabat"],
                "SPEED": ["late", "fast", "slow", "arrived", "delayed", "delay",
                          "early", "time", "took"],
                "DRIVER": ["driver", "courier", "rider", "guy"],
                "PACKAGING": ["package", "packaging", "box", "bag", "spilled",
                              "damaged", "sealed", "cold", "leaked"],
                "WRONG ORDER": ["wrong", "missing", "forgot", "mistake",
                                "incorrect", "mixed"],
            },
            "PLACE": {
                GENERAL: ["place", "location", "spot", "shop", "branch"],
                "CLEANLINESS": ["clean", "dirty", "smell", "smelly", "messy",
                                "bathroom", "toilet", "dust", "dusty", "stain"],
                "ATMOSPHERE": ["atmosphere", "vibe", "ambiance", "music", "decor",
                               "cozy", "noisy", "quiet", "loud", "lighting",
                               "aesthetic"],
                "SEATING & SPACE": ["seat", "table", "chair", "crowded",
                                    "spacious", "space", "packed", "outdoor",
                                    "terrace", "indoor"],
                "PARKING & ACCESS": ["parking", "park", "access", "located", "far",
                                     "near", "entrance", "valet"],
            },
            "HOTEL": {
                GENERAL: ["hotel", "resort", "airbnb", "stay", "stayed", "night",
                          "chalet", "hostel"],
                "ROOMS": ["room", "bed", "pillow", "shower", "towel", "ac",
                          "balcony", "suite", "mattress"],
                "RECEPTION & BOOKING": ["reception", "checkin", "checkout",
                                        "booking", "booked", "reservation", "key"],
                "FACILITIES": ["pool", "spa", "elevator", "beach", "buffet",
                               "facility"],
                "HOUSEKEEPING": ["housekeeping", "cleaning", "sheet", "cleaned",
                                 "maid"],
            },
            "TECHNOLOGY": {
                GENERAL: ["device", "tech", "gadget", "electronic"],
                "PHONES": ["phone", "iphone", "samsung", "android", "smartphone",
                           "mobile", "camera"],
                "LAPTOPS & PCS": ["laptop", "computer", "pc", "keyboard", "mouse",
                                  "monitor", "macbook", "printer", "tablet", "ipad"],
                "BATTERY & CHARGING": ["battery", "charge", "charger", "charging",
                                       "dies", "drain", "drains", "power"],
                "SOFTWARE & APPS": ["app", "software", "update", "bug", "crash",
                                    "crashes", "lag", "laggy", "website", "login",
                                    "feature", "version", "install", "glitch"],
                "INTERNET": ["internet", "wifi", "connection", "signal",
                             "network", "router", "ogero", "touch", "alfa"],
            },
            "CLOTHING": {
                GENERAL: ["clothes", "clothing", "outfit", "wear", "shirt",
                          "dress", "pant", "jean", "jacket", "hoodie"],
                "FIT & SIZE": ["size", "fit", "fits", "tight", "loose", "small",
                               "large", "big", "short", "long"],
                "MATERIAL & QUALITY": ["material", "fabric", "cotton", "quality",
                                       "soft", "thin", "thick", "itchy", "ripped",
                                       "torn"],
                "STYLE": ["color", "design", "style", "pattern", "look", "looks",
                          "cute", "ugly", "pretty", "trendy"],
                "SHOES": ["shoe", "sneaker", "boot", "heel", "sandal"],
            },
            "MOVIES & SHOWS": {
                GENERAL: ["movie", "film", "series", "show", "cinema", "netflix",
                          "episode", "season", "watched", "watch"],
                "ACTING": ["actor", "actress", "acting", "cast", "performance",
                           "character", "role"],
                "STORY": ["plot", "story", "ending", "twist", "script", "scene",
                          "boring", "predictable", "writing"],
                "VISUALS & SOUND": ["effect", "cgi", "visual", "soundtrack",
                                    "cinematography", "sound", "animation"],
            },
            "MUSIC": {
                GENERAL: ["music", "song", "album", "artist", "band", "singer",
                          "rapper", "spotify", "playlist"],
                "VOCALS": ["voice", "vocal", "singing", "sing", "sings"],
                "LYRICS": ["lyric", "lyrics", "meaning", "words"],
                "BEAT & PRODUCTION": ["beat", "production", "melody", "guitar",
                                      "drum", "bass", "instrumental"],
                "CONCERTS": ["concert", "live", "stage", "crowd", "ticket",
                             "festival"],
            },
            "BOOKS": {
                GENERAL: ["book", "novel", "author", "read", "reading", "writer"],
                "STORY & CHARACTERS": ["plot", "story", "character", "ending",
                                       "twist"],
                "WRITING STYLE": ["writing", "style", "chapter", "page",
                                  "written", "language", "description"],
            },
            "GAMES": {
                GENERAL: ["game", "gaming", "gamer", "playstation", "ps",
                          "xbox", "nintendo", "console", "steam"],
                "GAMEPLAY": ["gameplay", "level", "mission", "control",
                             "mechanic", "difficulty", "boss", "fun", "addictive"],
                "GRAPHICS": ["graphics", "visual", "fps", "resolution", "realistic"],
                "ONLINE & MULTIPLAYER": ["multiplayer", "online", "server", "lag",
                                         "matchmaking", "player", "cheater",
                                         "hacker"],
            },
            "TRAVEL": {
                GENERAL: ["trip", "travel", "traveled", "vacation", "holiday",
                          "abroad"],
                "FLIGHTS": ["flight", "airline", "plane", "airport", "pilot",
                            "luggage", "baggage", "boarding", "mea"],
                "TOURS & GUIDES": ["tour", "guide", "excursion", "itinerary",
                                   "sightseeing", "hike", "hiking"],
                "DESTINATIONS": ["beach", "city", "country", "mountain", "village",
                                 "view", "visit", "visited", "island"],
            },
            "TRANSPORT": {
                GENERAL: ["transport", "transportation", "ride", "commute"],
                "TAXI & UBER": ["taxi", "uber", "cab", "bolt"],
                "BUS & VAN": ["bus", "van", "stop", "route"],
                "TRAFFIC & ROADS": ["traffic", "road", "highway", "jam",
                                    "pothole", "accident"],
                "CARS": ["car", "engine", "mechanic", "gas", "fuel", "tire",
                         "garage"],
            },
            "HEALTH": {
                GENERAL: ["health", "medical", "healthcare"],
                "DOCTORS": ["doctor", "dr", "physician", "dentist", "specialist",
                            "diagnosis", "checkup"],
                "HOSPITALS & CLINICS": ["hospital", "clinic", "emergency", "er",
                                        "nurse", "appointment", "patient",
                                        "surgery", "treatment"],
                "PHARMACY": ["pharmacy", "medicine", "pill", "prescription",
                             "pharmacist"],
                "GYM & FITNESS": ["gym", "trainer", "workout", "equipment",
                                  "machine", "membership", "fitness", "coach"],
            },
            "SHOPPING": {
                GENERAL: ["shop", "store", "mall", "shopping", "bought", "buy",
                          "purchase", "purchased", "supermarket", "market"],
                "ONLINE SHOPPING": ["online", "website", "amazon", "shein",
                                    "cart", "checkout", "shipping", "shipped",
                                    "tracking", "aliexpress"],
                "RETURNS & REFUNDS": ["return", "returned", "refund", "exchange",
                                      "warranty", "receipt"],
                "PRODUCTS & STOCK": ["product", "item", "stock", "available",
                                     "brand", "variety", "selection"],
            },
            "JOB": {
                GENERAL: ["job", "work", "company", "career", "working", "worked"],
                "MANAGEMENT": ["boss", "manager", "supervisor", "management", "hr"],
                "SALARY": ["salary", "pay", "paid", "raise", "bonus", "wage",
                           "underpaid"],
                "COWORKERS": ["coworker", "colleague", "team", "teammate"],
                "HOURS": ["hour", "shift", "overtime", "schedule", "weekend",
                          "remote", "vacation"],
                "HIRING": ["interview", "hired", "hiring", "application",
                           "internship", "recruiter", "applied"],
            },
            "SPORTS": {
                GENERAL: ["sport", "match", "team", "player", "league", "season"],
                "FOOTBALL": ["football", "soccer", "goal", "penalty", "fifa",
                             "striker", "goalkeeper"],
                "BASKETBALL": ["basketball", "nba", "court", "dunk", "hoop"],
                "REFEREE": ["referee", "ref", "var", "foul", "card", "offside"],
                "FANS & STADIUM": ["stadium", "fan", "crowd", "ticket", "seat"],
            },
        }

    def base_forms(self, word):
        """Return the word and its singular forms: 'classes' -> class, 'exams' -> exam."""
        forms = [word]
        if word.endswith("ies"):
            forms.append(word[:-3] + "y")      # "studies" -> "study"
        if word.endswith("es"):
            forms.append(word[:-2])            # "classes" -> "class"
        if word.endswith("s"):
            forms.append(word[:-1])            # "exams" -> "exam"
        return forms

    def find_keywords(self, words, keywords):
        """Return (list of review words found in keywords, position of the first one)."""
        found = []
        first = len(words)
        for position in range(len(words)):
            word = words[position]
            for form in self.base_forms(word):
                if form in keywords and word not in found:
                    found.append(word)
                    if position < first:
                        first = position
        return found, first

    def is_better(self, count, first, best_count, best_first):
        """More keywords wins. Same number -> the one that appears first wins."""
        if count > best_count:
            return True
        return count == best_count and count > 0 and first < best_first

    def detect(self, words):
        """Return (topic, subtopic, keywords found)."""
        # step 1: find the topic (all its keywords count, GENERAL included)
        best_topic = NO_TOPIC
        best_count = 0
        best_first = len(words)
        best_found = []
        for topic in self.topics:
            all_keywords = []
            for subtopic in self.topics[topic]:
                all_keywords += self.topics[topic][subtopic]
            found, first = self.find_keywords(words, all_keywords)
            if self.is_better(len(found), first, best_count, best_first):
                best_topic = topic
                best_count = len(found)
                best_first = first
                best_found = found

        if best_topic == NO_TOPIC:
            return NO_TOPIC, GENERAL, []

        # step 2: find the subtopic inside that topic (GENERAL is skipped)
        best_subtopic = GENERAL
        best_count = 0
        best_first = len(words)
        for subtopic in self.topics[best_topic]:
            if subtopic == GENERAL:
                continue
            found, first = self.find_keywords(words, self.topics[best_topic][subtopic])
            if self.is_better(len(found), first, best_count, best_first):
                best_subtopic = subtopic
                best_count = len(found)
                best_first = first

        return best_topic, best_subtopic, best_found


# =====================================================================
# CLASS 3: Review  - one review, its topic and its result
# =====================================================================
class Review:
    def __init__(self, text, label="", score=0.0, reasons=None,
                 topic=NO_TOPIC, subtopic=GENERAL):
        self.text = text
        self.label = label
        self.score = score
        self.reasons = reasons if reasons is not None else []
        self.topic = topic
        self.subtopic = subtopic

    def topic_name(self):
        return self.topic + " > " + self.subtopic

    def to_line(self):
        """Turn the review into one line of text for the file."""
        return self.label + "|" + str(round(self.score, 2)) + "|" + \
               self.topic + "/" + self.subtopic + "|" + self.text

    @staticmethod
    def from_line(line):
        """Rebuild a review from one line of the file."""
        parts = line.strip().split("|", 3)
        if len(parts) == 3:                     # old line without a topic
            parts = [parts[0], parts[1], NO_TOPIC, parts[2]]
        if len(parts) != 4:
            return None
        try:
            score = float(parts[1])
        except ValueError:
            return None
        topic_parts = parts[2].split("/", 1)
        topic = topic_parts[0]
        if topic == GENERAL:                    # old files used GENERAL for "no topic"
            topic = NO_TOPIC
        subtopic = topic_parts[1] if len(topic_parts) == 2 else GENERAL
        return Review(parts[3], parts[0], score, None, topic, subtopic)


# =====================================================================
# CLASS 4: ReviewAnalyzer  - decides positive / negative / neutral
# =====================================================================
class ReviewAnalyzer:
    def __init__(self, word_bank, topic_detector):
        self.word_bank = word_bank
        self.topic_detector = topic_detector

    def clean(self, text):
        """Lowercase, split "n't" into "not", remove punctuation, return a list of words."""
        text = text.lower()
        text = text.replace("can't", "can not").replace("won't", "will not")
        text = text.replace("n't", " not")
        cleaned = ""
        for char in text:
            if char.isalpha() or char == " ":
                cleaned += char
            else:
                cleaned += " "
        words = []
        for word in cleaned.split():
            if word in ("dont", "didnt", "doesnt", "isnt", "wasnt", "werent", "arent"):
                words.append(word[:-2])      # "didnt" -> "did" + "not"
                words.append("not")
            else:
                words.append(word)
        return words

    def analyze(self, text, question=None):
        """Analyze one answer. If the answer has no topic keywords (like
        "not really"), the topic is taken from the question it answers."""
        words = self.clean(text)
        total = 0.0
        reasons = []
        found_but = False

        # ---- topic (always automatic) ----
        topic, subtopic, keywords = self.topic_detector.detect(words)
        if len(keywords) > 0:
            topic_reason = "Topic " + topic + " > " + subtopic + \
                           " detected from: " + ", ".join(keywords)
        else:
            topic_reason = "No topic keywords found, topic set to " + NO_TOPIC
            if question is not None:
                topic, subtopic, keywords = self.topic_detector.detect(self.clean(question))
                if len(keywords) > 0:
                    topic_reason = "Topic " + topic + " > " + subtopic + \
                                   " taken from the question (" + ", ".join(keywords) + ")"

        # ---- sentiment ----
        i = 0
        while i < len(words):
            if words[i] == "but":
                found_but = True
                total = total / 2       # what comes after "but" matters more
                reasons.append("'but' found: the part after it counts more")
                i += 1
                continue

            # try the longest combination first: 4 words, then 3, 2, 1
            matched = False
            for size in (4, 3, 2, 1):
                phrase = " ".join(words[i:i + size])
                if len(words[i:i + size]) == size:
                    score = self.word_bank.get_score(phrase)
                    if score is not None:
                        total += score
                        if score != 0:
                            reasons.append("'" + phrase + "' gives " + format(score, "+.1f"))
                        i += size
                        matched = True
                        break
            if not matched:
                i += 1

        if total > 0.5:
            label = "POSITIVE"
        elif total < -0.5:
            label = "NEGATIVE"
        else:
            label = "NEUTRAL"

        reasons.append(self.comment(label, total, reasons, found_but))
        reasons.insert(0, topic_reason)
        return Review(text, label, total, reasons, topic, subtopic)

    def comment(self, label, total, reasons, found_but):
        """A short sentence that explains the verdict."""
        if label == "POSITIVE":
            return "The reviewer sounds HAPPY because the positive words win (total " + \
                   format(total, "+.1f") + ")."
        if label == "NEGATIVE":
            return "The reviewer sounds UNHAPPY because the negative words win (total " + \
                   format(total, "+.1f") + ")."
        if len(reasons) == 0 or (len(reasons) == 1 and found_but):
            return "NEUTRAL: no opinion words were found, it is just a description."
        return "NEUTRAL: the good and bad points cancel out, or the words are weak (total " + \
               format(total, "+.1f") + ")."


# =====================================================================
# CLASS 5: ReviewHistory  - keeps all reviews and saves them to a file
# =====================================================================
class ReviewHistory:
    def __init__(self, filename):
        self.filename = filename
        self.reviews = []

    def add(self, review):
        self.reviews.append(review)
        self.save()

    def save(self):
        with open(self.filename, "w", encoding="utf-8") as file:
            for review in self.reviews:
                file.write(review.to_line() + "\n")

    def load(self):
        if not os.path.exists(self.filename):
            return
        with open(self.filename, encoding="utf-8") as file:
            for line in file:
                review = Review.from_line(line)
                if review is not None:
                    self.reviews.append(review)

    def topics_used(self):
        """Sorted list of topics that have reviews (OTHER is always last)."""
        topics = []
        for review in self.reviews:
            if review.topic not in topics and review.topic != NO_TOPIC:
                topics.append(review.topic)
        topics.sort()
        for review in self.reviews:
            if review.topic == NO_TOPIC:
                topics.append(NO_TOPIC)
                break
        return topics

    def subtopics_used(self, topic):
        """Sorted list of subtopics of one topic (GENERAL is always last)."""
        subtopics = []
        for review in self.reviews:
            if review.topic == topic and review.subtopic not in subtopics \
                    and review.subtopic != GENERAL:
                subtopics.append(review.subtopic)
        subtopics.sort()
        for review in self.reviews:
            if review.topic == topic and review.subtopic == GENERAL:
                subtopics.append(GENERAL)
                break
        return subtopics

    def get_reviews(self, topic, subtopic):
        result = []
        for review in self.reviews:
            if review.topic == topic and review.subtopic == subtopic:
                result.append(review)
        return result

    def count_labels(self, topic=None, subtopic=None):
        """Count the labels. A topic and/or subtopic can be given to filter."""
        counts = {"POSITIVE": 0, "NEGATIVE": 0, "NEUTRAL": 0}
        for review in self.reviews:
            if topic is not None and review.topic != topic:
                continue
            if subtopic is not None and review.subtopic != subtopic:
                continue
            if review.label in counts:
                counts[review.label] += 1
        return counts


# =====================================================================
# CLASS 6: QuestionBank  - chooses the next question from the last answer
# =====================================================================
class QuestionBank:
    def __init__(self, topic_detector):
        self.topic_detector = topic_detector      # used for its base_forms()
        self.first_question = "How was your experience?"
        self.add_question = "What else would you like to tell us?"

        # (keywords, follow-up question). The FIRST rule that matches is used.
        self.rules = [
            (["complaint", "complain", "complained", "problem", "issue"],
             "What were your complaints exactly?"),
            (["suggestion", "suggest", "improve", "improvement", "change"],
             "What would you suggest we improve?"),
            (["recommend", "recommended"],
             "Why would or wouldn't you recommend it to others?"),
            (["rude", "staff", "waiter", "employee", "service", "attitude"],
             "How were you treated by the staff?"),
            (["wait", "waited", "waiting", "late", "slow", "delay", "delayed"],
             "How long did you have to wait?"),
            (["price", "expensive", "cheap", "money", "cost", "overpriced", "worth"],
             "What do you think about the prices?"),
            (["dirty", "clean", "smell", "messy"],
             "How clean was the place?"),
            (["food", "taste", "meal", "dish", "delicious", "bland"],
             "Which dish did you try and how did it taste?"),
            (["delivery", "order", "driver"],
             "How was the delivery and the condition of your order?"),
            (["professor", "doctor", "teacher", "instructor", "explain"],
             "How do the professors explain the material?"),
            (["exam", "grade", "gpa", "midterm", "final", "quiz"],
             "Are the exams fair compared to what is taught?"),
            (["course", "class", "homework", "assignment", "workload", "project"],
             "How heavy is the workload in your courses?"),
            (["uni", "university", "college", "campus"],
             "What do you like or dislike the most about your university?"),
            (["room", "hotel", "bed"],
             "How comfortable was your room?"),
            (["app", "website", "phone", "laptop", "bug", "crash"],
             "What problems did you face with the device or app?"),
        ]

    def has_keyword(self, words, keywords):
        for word in words:
            for form in self.topic_detector.base_forms(word):
                if form in keywords:
                    return True
        return False

    def next_question(self, words, review, asked):
        """Choose the next question. Returns None if there is nothing new to ask.
        1. a question triggered by a keyword in the answer
        2. a question about the detected subtopic
        3. a question based on the feeling (positive / negative)"""
        for keywords, question in self.rules:
            if question not in asked and self.has_keyword(words, keywords):
                return question

        if review.subtopic != GENERAL:
            question = "Can you tell us more about the " + review.subtopic.lower() + "?"
            if question not in asked:
                return question

        if review.label == "NEGATIVE":
            question = "Sorry to hear that. What could have been better?"
        elif review.label == "POSITIVE":
            question = "Glad to hear it! What did you like the most?"
        else:
            question = "Could you explain a bit more?"
        if question not in asked:
            return question
        return None


# =====================================================================
# CLASS 7: Survey  - runs one survey and keeps its questions and answers
# =====================================================================
class Survey:
    MAX_FOLLOW_UPS = 4          # follow-up questions in one round
    STOP_ANSWERS = ("no", "nope", "nothing", "none", "nah", "no thanks",
                    "thats it", "that is it", "nothing else", "no thank you")

    def __init__(self, analyzer, question_bank):
        self.analyzer = analyzer
        self.question_bank = question_bank
        self.questions = []        # the questions that were asked
        self.reviews = []          # the analyzed answers (same order)

    def ask(self, question):
        """Ask one question and return a valid answer."""
        while True:
            answer = input("\n" + question + "\n> ").strip()
            if len(answer) == 0:
                print("Please write an answer.")
            elif "|" in answer:
                print("Please don't use the | character.")
            else:
                return answer

    def is_stop_answer(self, answer):
        cleaned = " ".join(self.analyzer.clean(answer))
        return cleaned in self.STOP_ANSWERS

    def ask_yes_no(self, question):
        while True:
            answer = input("\n" + question + " (y/n): ").strip().lower()
            if answer in ("y", "yes"):
                return True
            if answer in ("n", "no"):
                return False
            print("Please type y or n.")

    def run_round(self, start_question):
        """One round: the start question, then follow-ups chosen from the answers."""
        asked = []
        question = start_question
        follow_ups = 0
        while question is not None:
            asked.append(question)
            answer = self.ask(question)
            if self.is_stop_answer(answer):
                break
            review = self.analyzer.analyze(answer, question)
            self.questions.append(question)
            self.reviews.append(review)
            if follow_ups == self.MAX_FOLLOW_UPS:
                break
            words = self.analyzer.clean(answer)
            question = self.question_bank.next_question(words, review, asked)
            follow_ups += 1

    def run(self):
        print("\n" + "-" * 50)
        print("SURVEY  (type 'no' or 'nothing' to skip a question)")
        print("-" * 50)
        self.run_round(self.question_bank.first_question)
        while self.ask_yes_no("Would you like to add anything?"):
            self.run_round(self.question_bank.add_question)
        print("\nThank you for taking the survey!")

    def total_score(self):
        total = 0.0
        for review in self.reviews:
            total += review.score
        return total


# =====================================================================
# CLASS 8: App  - the menu, the results and the statistics
# =====================================================================
class App:
    def __init__(self):
        self.word_bank = WordBank(WORD_BANK_FILE)
        self.topic_detector = TopicDetector()
        self.analyzer = ReviewAnalyzer(self.word_bank, self.topic_detector)
        self.question_bank = QuestionBank(self.topic_detector)
        self.history = ReviewHistory(HISTORY_FILE)
        self.history.load()

    def get_choice(self):
        while True:
            choice = input("Choose an option (1-4): ").strip()
            if choice in ("1", "2", "3", "4"):
                return choice
            print("Invalid choice, please type 1, 2, 3 or 4.")

    def take_survey(self):
        survey = Survey(self.analyzer, self.question_bank)
        survey.run()
        if len(survey.reviews) == 0:
            print("No answers were given, nothing to analyze.")
            return
        for review in survey.reviews:
            self.history.add(review)
        self.show_survey_results(survey)
        self.show_statistics()
        print("\n(answers saved to " + HISTORY_FILE + ")")

    def show_survey_results(self, survey):
        """The analysis of every answer of this survey, then an overall verdict."""
        print("\n" + "=" * 50)
        print("ANALYSIS OF YOUR ANSWERS")
        print("=" * 50)
        for number in range(len(survey.reviews)):
            review = survey.reviews[number]
            print("\nQ" + str(number + 1) + ": " + survey.questions[number])
            print("A:  " + review.text)
            print("    Topic: " + review.topic_name())
            print("    Result: " + review.label + " (" + format(review.score, "+.1f") + ")")
            for reason in review.reasons:
                print("      -", reason)

        total = survey.total_score()
        if total > 0.5:
            verdict = "POSITIVE - overall the person is satisfied."
        elif total < -0.5:
            verdict = "NEGATIVE - overall the person is not satisfied."
        else:
            verdict = "NEUTRAL - the good and bad points balance out."
        print("\nOVERALL SURVEY RESULT: " + verdict + " (total " + format(total, "+.1f") + ")")

        # topics talked about in this survey, and the best / worst one
        topic_scores = {}
        for review in survey.reviews:
            name = review.topic_name()
            if name not in topic_scores:
                topic_scores[name] = 0.0
            topic_scores[name] += review.score
        names = sorted(topic_scores.keys())
        print("Topics mentioned:")
        for name in names:
            print("  - " + name + " (" + format(topic_scores[name], "+.1f") + ")")
        best = names[0]
        worst = names[0]
        for name in names:
            if topic_scores[name] > topic_scores[best]:
                best = name
            if topic_scores[name] < topic_scores[worst]:
                worst = name
        if topic_scores[best] > 0.5:
            print("Liked the most:    " + best)
        if topic_scores[worst] < -0.5:
            print("Disliked the most: " + worst)

    def show_history(self):
        """Show the past answers grouped and sorted by topic and subtopic."""
        if len(self.history.reviews) == 0:
            print("No answers yet.")
            return
        for topic in self.history.topics_used():
            print("\n=== " + topic + " ===")
            for subtopic in self.history.subtopics_used(topic):
                print("  > " + subtopic)
                for review in self.history.get_reviews(topic, subtopic):
                    print("      " + review.label.ljust(9),
                          "(" + format(review.score, "+.1f") + ")", "-", review.text)

    def plural(self, number):
        if number == 1:
            return "1 answer"
        return str(number) + " answers"

    def counts_text(self, counts):
        """Turn the counts into one line: POSITIVE 2 (67%) | NEGATIVE 1 (33%) | ..."""
        total = counts["POSITIVE"] + counts["NEGATIVE"] + counts["NEUTRAL"]
        pieces = []
        for label, count in counts.items():
            percent = round(count * 100 / total)
            pieces.append(label + " " + str(count) + " (" + str(percent) + "%)")
        return " | ".join(pieces)

    def show_statistics(self):
        """Statistics of ALL saved answers, sorted by topic, then subtopic."""
        if len(self.history.reviews) == 0:
            print("No answers yet.")
            return
        print("\n" + "=" * 50)
        print("STATISTICS BY TOPIC (all surveys)")
        print("=" * 50)
        for topic in self.history.topics_used():
            counts = self.history.count_labels(topic)
            total = counts["POSITIVE"] + counts["NEGATIVE"] + counts["NEUTRAL"]
            print("\n=== " + topic + " (" + self.plural(total) + ") ===")
            print("  " + self.counts_text(counts))
            for subtopic in self.history.subtopics_used(topic):
                sub_counts = self.history.count_labels(topic, subtopic)
                sub_total = sub_counts["POSITIVE"] + sub_counts["NEGATIVE"] + \
                            sub_counts["NEUTRAL"]
                print("  > " + subtopic + " (" + str(sub_total) + "): " +
                      self.counts_text(sub_counts))
        print("\n=== ALL TOPICS (" + self.plural(len(self.history.reviews)) + ") ===")
        print("  " + self.counts_text(self.history.count_labels()))

    def run(self):
        print("=" * 50)
        print("SURVEY ANALYZER")
        print("Word bank:", format(self.word_bank.size(), ","), "combinations loaded from",
              WORD_BANK_FILE)
        print("=" * 50)
        while True:
            print("\n1. Take the survey")
            print("2. Show past answers (by topic)")
            print("3. Show statistics (by topic)")
            print("4. Exit")
            choice = self.get_choice()
            if choice == "1":
                self.take_survey()
            elif choice == "2":
                self.show_history()
            elif choice == "3":
                self.show_statistics()
            else:
                print("Goodbye!")
                break


if __name__ == "__main__":
    if not os.path.exists(WORD_BANK_FILE):
        print("Error: " + WORD_BANK_FILE + " was not found.")
        print("Put word_bank.txt in the same folder as this program.")
    else:
        App().run()
