
import time
from datetime import datetime

def login():
    username = input("Enter username: ")
    password = input("Enter password: ")

    with open("students.txt", "r") as file:
        for line in file:
            stored_user, stored_pass = line.strip().split(",")

            if username == stored_user and password == stored_pass:
                print("Login successful")
                return username

    print("Invalid login")
    return None


# ---------- LOGIN ----------
user = login()
if user is None:
    exit()


# ---------- QUESTIONS ----------
questions = [
    {
        "question": "What is Python?",
        "options": [
            "A. Snake",
            "B. Programming Language",
            "C. Car",
            "D. Game"
        ],
        "answer": "B"
    },
    {
        "question": "Which keyword is used to define a function in Python?",
        "options": [
            "A. func",
            "B. def",
            "C. function",
            "D. define"
        ],
        "answer": "B"
    }
]


# ---------- TIMER SETUP ----------
time_limit = 60  # total exam time in seconds
start_time = time.time()

score = 0


# ---------- EXAM LOOP WITH LIVE TIMER ----------
for q in questions:
    elapsed_time = int(time.time() - start_time)
    remaining_time = time_limit - elapsed_time

    if remaining_time <= 0:
        print("\n⏰ Time is up! Exam submitted automatically.")
        break

    print("\n----------------------------------")
    print(f"⏱️ Time Remaining: {remaining_time} seconds")
    print(q["question"])

    for opt in q["options"]:
        print(opt)

    answer = input("Enter your answer (A/B/C/D): ").upper()

    if answer == q["answer"]:
        score += 1


# ---------- RESULT ----------
total_questions = len(questions)
percentage = (score / total_questions) * 100
status = "PASS" if percentage >= 40 else "FAIL"

print("\n===== RESULT =====")
print("Score:", score, "/", total_questions)
print("Percentage:", percentage)
print("Status:", status)


# ---------- SAVE RESULT ----------
with open("results.txt", "a") as file:
    file.write(
        f"Username: {user}, "
        f"Score: {score}/{total_questions}, "
        f"Percentage: {percentage}%, "
        f"Status: {status}, "
        f"Date: {datetime.now()}\n"
    )
