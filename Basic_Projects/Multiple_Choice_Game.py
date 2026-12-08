from Question import Question

Question_prompt = ["What color are apples?\n (a) Red/Green\n (b) Purple\n (c) Orange\n\n",
                   "What color are bananas?\n (a) Teal\n (b) Magneta\n (c) Yellow\n\n",
                   "What color are Oranges?\n (a) Orange\n (b) Red\n (c) Purple\n\n"]


questions = [Question(Question_prompt[0], "a"), Question(Question_prompt[1], "c"), Question(Question_prompt[2], "a")]

def run_test(questions):
    score = 0
    for question in questions:
        answer = input(question.prompt)
        if answer == question.answer:
            score +=1

    print("You got " + str(score) + "/" + str(len(questions)) + " Corect")


run_test(questions)         
