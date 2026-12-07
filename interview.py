import json


class Interview:
    def __init__(self, questions, ai):
        self.questions = questions
        self.answers = []
        self.ai = ai
        self.score = []

    def run(self):
        for q in self.questions:
            print(q)
            ans = input("Your answer: ")
            self.answers.append(ans)

            judge = f'Question: {q}\nAnswer: {ans}\nReply ONLY JSON: {{"score": 0-10, "feedback": "one line"}}'
            reply = self.ai.ask(judge)
            result = json.loads(reply)
            print("Score:", result["score"], "-", result["feedback"])
            self.score.append(result["score"])

    def summary(self):
        print(f"Answered: {len(self.answers)} / {len(self.questions)}")