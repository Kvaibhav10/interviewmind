from json import JSONDecodeError

from question import Question
from interview import Interview
from ai_client import AiClient
import json

ai = AiClient()
prompt = 'Give 3 Python interview questions. Reply ONLY with a JSON list like [{"question": "...", "topic": "...", "difficulty": "..."}]'
text = ai.ask(prompt)
print(text)


# old code stays below for now
try:
    data = json.loads(text)
except JSONDecodeError:
    print("AI give bad response")
    data = []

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

