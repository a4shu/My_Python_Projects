def run_quiz():  # def का उपयोग Function बनाने के लिए होता है और run_quiz() पूरा Quiz चलाने का काम करता है।

    questions = [  # List में Quiz के सभी Questions, उनके Options और सही Answers Dictionary के रूप में Store किए गए हैं।
        {
            "question": "What is the capital of France?",
            "options": ["A) Berlin", "B) Madrid", "C) Paris", "D) Rome"],
            "answer": "C) Paris"
        },
        {
            "question": "What is 2 + 2?",
            "options": ["A) 3", "B) 4", "C) 5", "D) 6"],
            "answer": "B) 4"
        },
        {
            "question": "What is the largest planet in our solar system?",
            "options": ["A) Earth", "B) Jupiter", "C) Saturn", "D) Mars"],
            "answer": "B) Jupiter"
        },
        {
            "question": "Who wrote 'Hamlet'?",
            "options": ["A) Charles Dickens", "B) Mark Twain", "C) William Shakespeare", "D) Jane Austen"],
            "answer": "C) William Shakespeare"
        }
    ]

    score = 0  # Variable में User का Score Store होगा और शुरुआत में Score शून्य रखा गया है।

    for index, q in enumerate(questions):  # enumerate() Questions के साथ उनकी गिनती भी देता है; index में नंबर और q में Question की जानकारी आती है।
        print(f"Q{index + 1}: {q['question']}")  # f-string की मदद से Question का नंबर और उसका Text स्क्रीन पर दिखाया जाता है।
        
        for option in q['options']:  # दूसरा Loop मौजूदा Question के सभी Options को एक-एक करके दिखाता है।
            print(option)  # print() स्क्रीन पर एक Option दिखाता है।
        
        user_answer = input("Your answer(A/B/C/D): ")  # input() User से Answer लेता है और उसे user_answer Variable में Store करता है।

        if user_answer.strip().upper() == q['answer'][0]:  # strip() अतिरिक्त खाली जगह हटाता है, upper() अक्षरों को बड़े अक्षरों में बदलता है और [0] सही Answer का पहला अक्षर निकालता है।
            print("Correct!\n")  # अगर User का Answer सही है तो Correct का संदेश दिखाता है।
            score += 1  # सही Answer मिलने पर Score में एक अंक जोड़ता है।

    print(f"Your final score is {score}/{len(questions)}")  # len() कुल Questions गिनता है और f-string अंतिम Score दिखाती है।

run_quiz()  # Function को Call करके Quiz शुरू करता है।