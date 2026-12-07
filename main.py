from json import JSONDecodeError

from question import Question
from interview import Interview
from ai_client import AiClient
import json

ai = AiClient()
prompt = 'Give 3 Python interview questions. Reply ONLY with a JSON list like [{"question": "...", "topic": "...", "difficulty": "..."}]'



data = []
for attempt in range(3):
    text = ai.ask(prompt)
    try:
        data = json.loads(text)
        break
    except JSONDecodeError as e:
        print(f"Bad reply, retry {attempt + 1}")
        print(len(text), repr(text[-200:]))
        print(e)

worng = []
question_list = []
for d in data:
    worng.append(d["topic"])
    q = Question.form_dict(d)          # dict → Question object
    question_list.append(q)            # keep it in the pile


interview = Interview(question_list,ai)  # make the interviewer, hand it the pile
interview.run()                        # call on the OBJECT (small i)
interview.summary()
print(worng)

