
def quiz_game():
    print("Welcome to the quiz game")
    score = 0

    questions = [
        {
            "question": "What is the capital of India?",
            "options": ["1. Delhi", "2. Bengaluru", "3. Mumbai", "4. Kolkata"],
            "answer": "1"
        },
        {
            "question": "Which is the best city?",
            "options": ["1. Delhi", "2. Bengaluru", "3. Mumbai", "4. Kolkata"],
            "answer": "2"
        }
    ]

    for q in questions:
        print("\n" + q["question"])
        for option in q["options"]:
            print(option)

        answer = input("Enter the correct option number: ")
        if answer == q["answer"]:
            print("✅ That's correct!")
            score += 1
        else:
            print("❌ Wrong answer, try again!")

    print(f"\n🎯 You got {score} out of {len(questions)}")

quiz_game()
