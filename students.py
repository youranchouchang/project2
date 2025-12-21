class Student:
    def __init__(self, name, age, student_id, scores):
        self.name = name
        self.age = age
        self.student_id = student_id
        self.scores = scores

    def average_score(self):
        return sum(self.scores) / len(self.scores)

    def scholarship(self):
        avg = self.average_score()
        base = 6000 if avg >= 5 else 4000
        return base

class Aspirant(Student):
    def scholarship(self):
        avg = self.average_score()
        base = 8000 if avg >= 5 else 6000
        return base