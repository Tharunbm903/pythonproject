def quiz_game():

    print("welcom to the quiz game hi")
 
    score=0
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
        
        print("\n"+q["question"])


        for options in q["options"]: 
     
         print(options)

         answer=input("enter the correct option")
         if answer==q["answer"]:
            print("thats correct")
            score+=1
        else:
            print("its not a correct answer try agin")
    print("you got scor{score}")
quiz_game()








    
     
     
     
