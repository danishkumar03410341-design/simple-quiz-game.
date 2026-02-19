# Simple Quiz Game 🎯

print("Welcome to the Simple Quiz Game!")

score = 0  # To keep track of correct answers

# Question 1
answer = input("1. What is 2 + 2 = ? ")
if answer == "4":
    print("Correct!")
    score += 1
else:
    print("Wrong!")

# Question 2
answer = input("2. What is 7 + 3 = ? ")
if answer == "10" :
    print("Correct!")
    score += 1
else:
    print("Wrong!")

# Question 3
answer = input("3. 5 + 10  = ? ")
if answer == "15" :
    print("Correct!")
    score += 1
else:
    print("Wrong!")

# Final score
print(f"Your score is {score}/3")
print("Thanks for playing!")
