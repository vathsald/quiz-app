import random


class Question:
    def __init__(self, question, answer):
        self.question = question
        self.answer = answer
q1 = Question("What is 5*5?", "25")
q2 = Question("What is the value of pi (first 2 decimals)?", "3.14")
q3 = Question("What is the full form of WWW?","world wide web")
q4 = Question( "When is Independence Day celebrated?","15 august")
q5 = Question("What is 7*7?","49")

questions=[q1,q2,q3,q4,q5]

score = 0
random.shuffle(questions)
for question in questions:
    print(question.question)
    user_answer = input("Enter the answer:").strip().lower()
    correct_answer = question.answer
    if user_answer == correct_answer:
        score += 1
        print("Correct answer")
    else:
        print("Wrong answer,Correct answer was:", correct_answer)
print("Total score:", score, "/", len(questions))
