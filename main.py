from question import Question
from interview import Interview          # NEW: bring in the interviewer

data = [
    {"question": "what is self?", "topic": "oops", "difficulty": "easy"},
    {"question": "what is object", "topic": "class", "difficulty": "medium"},
    {"question": "what is method", "topic": "methods", "difficulty": "hard"},
]
worng = []
question_list = []
for d in data:
    worng.append(d["topic"])
    q = Question.form_dict(d)          # dict → Question object
    question_list.append(q)            # keep it in the pile


interview = Interview(question_list)  # make the interviewer, hand it the pile
interview.run()                        # call on the OBJECT (small i)
interview.summary()
print(worng)