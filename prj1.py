# roll a dice game
import random
# for looping
while True:

# ask for input
    choice = input('Roll the dice (y/n): ')


# if the users enter y(yes)
# generate 2 random numbers
    if choice.lower() == 'y':
        die1 = random.randint(1, 6)
        die2 = random.randint(1, 6)
        total = die1 + die2 
        print(f'You entered ({die1}, {die2}), the total is {total}')



# if the user enter 
# end the program
    elif choice.lower() == 'n':
        print('Thanks for playing')
        break



# else
# print invalid choice
    else:
        print('Invalid Choice')
        
        
        
        
        





