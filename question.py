class Question:
    def __init__(self,text,topic,difficulty):
        self.text = text
        self.topic = topic
        self.difficulty = difficulty

    @classmethod
    def form_dict(cls,data):
        return cls(data["question"], data["topic"], data["difficulty"])

    def __str__(self):
        return f"[{self.topic} | {self.difficulty}] {self.text}"



