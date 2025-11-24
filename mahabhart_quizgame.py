
def ask_question(question, answer):
    print(question)
    user_answer = input("Your answer: ")

    if user_answer.lower() == answer.lower():
        print("Correct!\n")
        return 1
    else:
        print("Wrong! Correct answer is:", answer, "\n")
        return 0


print("Welcome to the Mahabharat Quiz!")
print("You will be asked 5 questions.\n")

score = 0

for i in range(5):

    if i == 0:
        score += ask_question(
            "Q1) Who was the eldest Pandava?\n"
            "a) Bhima\nb) Yudhishthira\nc) Arjuna\nd) Nakula",
            "b")

    elif i == 1:
        score += ask_question(
            "Q2) Who was the mother of Karna?\n"
            "a) Kunti\nb) Gandhari\nc) Draupadi\nd) Subhadra",
            "a")

    elif i == 2:
        score += ask_question(
            "Q3) What is Arjuna's bow called?\n"
            "a) Pinaka\nb) Sharanga\nc) Gandiva\nd) Vijaya",
            "c")

    elif i == 3:
        score += ask_question(
            "Q4) What was the real name of Vidura's mother?\n"
            "a) Sudeshna\nb) Parishrami\nc) Satyavati\nd) Ambika",
            "b")

    elif i == 4:
        score += ask_question(
            "Q5) Which Pandava disguised himself as Brihannala?\n"
            "a) Yudhishthira\nb) Bhima\nc) Nakula\nd) Arjuna",
            "d")

print("Quiz Finished!")
print("Your Score:", score, "/ 5")
