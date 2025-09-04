# Generate a quiz game
print("Welcome to the quiz game!")

# ask the user questions
while True:
    score = 0
    playing = input("Do you want to play? (y/n): ").lower()

    if playing == "y":
        print("Great! Let's start the game")
        break

    elif playing == "n":

        print("Sure!Thanks")
        quit()

    else:
        print("Please enter [y/n]: ")

answer = input('A fruit that has unusual name? : ')
if answer == 'dragonfruit'.lower():
    print("That's correct, here is your second question: ")
    score += 1

else:
    print("Wrong answer, next question")


# adding another questions....

answer = input('A fruit that is also a vegetable?: ')
if answer == 'tomato'.lower():
    print("That's correct, here is your third question: ")
    score += 1

else:
    print("Wrong answer, next question")


answer = input('What fruit do ghosts love the most?: ')
cleaned = answer.lower().replace(" ", "").replace("-", "")

if cleaned == 'booberries':
    print("That's correct, here is your fourth question: ")
    score += 1

else:
    print("Wrong answer, next question")


answer = input('Which fruit is always late to class?: ')
cleaned = answer.lower().replace(" ", "")
if cleaned == 'cherrylate':
    print("That's correct")
    score += 1

else:
    print("Wrong answer")


# keep the score
total_question = str(4)
print(f"You scored {score} out of {total_question}!")
