#number guessing game
import random

number_to_guess = random.randint(1, 100)

while True:
    try:
        number = int(input('Guess a number between 1 and 100: '))

#use if statement    
    
        if number > number_to_guess:
            print('Number is too big')
        
        elif number < number_to_guess:
            print('Number is too small')
        
        else:
            print('Congrats! Correct Number')  
            break 
    
    except ValueError:
        print('Invalid input')
  
             


