# Quiz game following Tech with Tim tutorial.
# Learning if, else statement and a bit more about input function

print("Welcome to my computer quiz!!")

playing = input("Do you want to play? ")
if playing.lower() != "yes":
    quit()

print("Okay! Let's Play :)")
score = 0

answer = input("What does CPU stand for? ")
if answer.lower() == "central processing unit":
    print("Correct!")
    score += 1
else:
    print("Wrong!")

answer = input("What does GPU stand for? ")
if answer.lower() == "graphic processing unit":
    print("Correct!")
    score += 1
else:
    print("Wrong!")

answer = input("What does RAM stand for? ")
if answer.lower() == "random access memory":
    print("Correct!")
    score += 1
else:
    print("Wrong!")

answer = input("What does ROM stand for? ").lower()
if answer == "read only memory":
    print("Correct!")
    score += 1
else:
    print("Wrong!")

answer = input("What does DP stand for? ").lower()
if answer == "display port":
    print("Correct!")
    score += 1
else:
    print("Wrong!")

if score ==1:
    print("You have scored " + str(score) + " point")
    print("You have scored " + str((score / 5) *100) + "%")
else:
    print("You have scored " + str(score) + " points")
    print("You have scored " + str((score / 5) * 100) + "%")