print("=== JAMB CBT PRACTICE ===")
print("By Lawal - Maths")
print("-------------------")

name = input("lawal yahaya mohammed: ")
score = 0

print("\nQ1: What is 5 + 7?")
a1 = int(input("Answer: "))
if a1 == 12:
    print("Correct!")
    score = score + 1
else:
    print("Wrong. Answer na 12")

print("\nQ2: What is 10 x 3?")
a2 = int(input("Answer: "))
if a2 == 30:
    print("Correct!")
    score = score + 1
else:
    print("Wrong. Answer na 30")

print("\nQ3: What is 100 / 4?")
a3 = int(input("Answer: "))
if a3 == 25:
    print("Correct!")
    score = score + 1
else:
    print("Wrong. Answer na 25")

print("\n--- RESULT ---")
print(name, "you scored", score, "/ 3")

if score >= 2:
    print("You PASS! You ready for JAMB.")
else:
    print("Keep practicing, you go pass.")