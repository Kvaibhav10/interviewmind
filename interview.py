class Interview:
    def __init__(self, questions):
        self.questions = questions      # the pile of Question cards
        self.answers = []               # empty notebook

    def run(self):
        for q in self.questions:
            print(q)                         # show the question
            ans = input("Your answer: ")     # ask
            self.answers.append(ans)         # save

    def summary(self):
        print(f"Answered: {len(self.answers)} / {len(self.questions)}")