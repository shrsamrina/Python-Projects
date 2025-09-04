# Choose Your Own Adventure

while True:
    playing = input('Do you want to play this game? (y/n): ')

    if playing == 'y':
        print("Great! Let's start")
        break

    elif playing == 'n':
        print('No problem, thx!')
        quit()

    else:
        print('Please choose (y/n)')

# Question 1
while True:
    answer = input(
        "You find a mysterious door in the forest. Do you: (open/knock/walk away)?: ").lower()
    if answer == 'open':
        print('You step inside a dimly lit room filled with glowing crystals.')
        break
    elif answer == 'knock':
        print('A small voice asks, “Who’s there?” You prepare to answer.')
        break
    elif answer == 'walk away':
        print('You continue down the path and stumble upon a sparkling stream.')
        break
    else:
        print('Enter a valid answer')
        continue  # goes back to the top of this question loop
