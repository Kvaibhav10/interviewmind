class Interview:
    def __init__(self, questions,ai):
        self.questions = questions      # the pile of Question cards
        self.answers = []               # empty notebook
        self.ai = ai
        self.score = []

    def run(self):
        for q in self.questions:
            print(q)                         # show the question
            ans = input("Your answer: ")     # ask
            self.answers.append(ans)         # save

    def summary(self):
        print(f"Answered: {len(self.answers)} / {len(self.questions)}")