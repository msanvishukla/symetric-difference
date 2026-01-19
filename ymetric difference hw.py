student_scores = {
    "Sam": 89,
    "Sham": 64,
    "Gail": 89,
    "Fred": 89,
    "Ani": 99,
    "Liam": 72,
    "Noah": 89,
    "Emma": 64,
    "Olivia": 72,
    "Ava": 99,
    "Sophia": 89,
    "Mason": 64,
    "Logan": 72,
    "Lucas": 89,
    "Ethan": 99,
    "Mia": 64,
    "Isabella": 72,
    "James": 89,
    "Benjamin": 64,
    "Charlotte": 99,
    "Amelia": 89,
    "Harper": 72,
    "Parul":73,
    "Miss":45,
    "Min":98,
    "Haj":99,
    "Hyun":97,
    "Jeog":96,
    "Min":86 }
print(" Your student's scores")
print(student_scores)
user = int(input("What score do want to find out who got       "))
for score in student_scores:
    if score == user:
        print(user)

