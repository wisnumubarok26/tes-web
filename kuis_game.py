def run_quiz():
    questions = [
        {
            "question": "What is the capital of France?",
            "options": ["a) Berlin", "b) Madrid", "c) Paris", "d) Rome"],
            "answer": "c"
        },
        {
            "question": "Which planet is known as the Red Planet?",
            "options": ["a) Earth", "b) Mars", "c) Jupiter", "d) Venus"],
            "answer": "b"
        },
        {
            "question": "What is the largest ocean in the world?",
            "options": ["a) Atlantic", "b) Indian", "c) Pacific", "d) Arctic"],
            "answer": "c"
        },
        {
            "question": "Who wrote the play 'Romeo and Juliet'?",
            "options": ["a) William Shakespeare", "b) Charles Dickens", "c) J.K. Rowling", "d) Mark Twain"],
            "answer": "a"
        },
        {
            "question": "How many continents are there on Earth?",
            "options": ["a) 5", "b) 6", "c) 7", "d) 8"],
            "answer": "c"
        }
    ]

    score = 0

    print(" Welcome to the General Knowledge Quiz!")
    print("Type the letter (a, b, c, d) for your answer.\n")

    for index, q in enumerate(questions):
        print(f"Q{index + 1}: {q['question']}")
        for option in q["options"]:
            print(option)
        answer = input("Your answer: ").lower()

        if answer == q["answer"]:
            print(" Correct!\n")
            score += 1
        else:
            print(f" Wrong! The correct answer was '{q['answer']}'\n")

    print(f" You got {score} out of {len(questions)} correct.")
    if score == len(questions):
        print(" Excellent! You are a genius!")
    elif score >= 3:
        print(" Good job!")
    else:
        print(" Keep learning, you'll get better!")

#run
run_quiz()
