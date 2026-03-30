import random

questions = [
    {"question": "What is 5*5?", "answer": "25"},
    {
        "question": "What is the value of pi (first 2 decimals)?",
        "answer": "3.14",
    },
    {"question": "What is the full form of WWW?", "answer": "world wide web"},
    {"question": "When is Independence Day celebrated?", "answer": "15 august"},
    {"question": "What is 7*7?", "answer": "49"},
]
score = 0
question = random.shuffle(questions)
for question in questions:
    print(question["question"])
    user_answer = input("Enter the answer:").strip().lower()
    correct_answer = question["answer"]
    if user_answer == correct_answer:
        score += 1
        print("Correct answer")
    else:
        print("Wrong answer,Correct answer was:", correct_answer)
print("Total score:", score, "/", len(questions))
