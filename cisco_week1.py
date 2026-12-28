
# Cisco Ideathon 2026 - Week 1
# Computer Basics and Digital Safety Baseline Quiz

print("===================================")
print(" CISCO IDEATHON - WEEK 1")
print(" BASELINE ASSESSMENT")
print("===================================")

name = input("Enter your name: ")

questions = [
    ("1. What does CPU stand for?",
     ["A. Central Processing Unit", "B. Computer Personal Unit",
      "C. Central Program Utility", "D. Control Processing User"], "A"),

    ("2. Which one is an operating system?",
     ["A. Python", "B. Windows", "C. HTML", "D. Google"], "B"),

    ("3. Which is a strong password practice?",
     ["A. Use your name", "B. Share your password",
      "C. Use a unique strong password", "D. Use 123456"], "C"),

    ("4. What should you do with a suspicious email link?",
     ["A. Click immediately", "B. Forward it to everyone",
      "C. Ignore safety warnings", "D. Avoid clicking and verify it"], "D"),

    ("5. Which shortcut is used to copy a file?",
     ["A. Ctrl + C", "B. Ctrl + V",
      "C. Ctrl + X", "D. Ctrl + Z"], "A")
]

score = 0

for question, options, answer in questions:
    print("\n" + question)
    for option in options:
        print(option)

    user_answer = input("Enter your answer (A/B/C/D): ").upper()

    if user_answer == answer:
        print("Correct!")
        score += 1
    else:
        print("Incorrect. Correct answer:", answer)

print("\n===================================")
print(" BASELINE ASSESSMENT RESULT")
print("===================================")
print("Student Name:", name)
print("Total Questions:", len(questions))
print("Correct Answers:", score)
print("Incorrect Answers:", len(questions) - score)
print("Score:", score, "/", len(questions))

print("\nAssessment completed successfully!")
