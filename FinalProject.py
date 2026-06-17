#This program is a guessing game in which the user guesses until they guess the
#correct number, and then asks if the user wants to play again. 

#import the random module 
import random 

#Open the file referencing the history of players and their guesses 

#display the history.txt data as leaderboard
print('

#create empty list for names global list 
names = [] 

#create empty list for guesses global list 
guesses = [] 

#Get the user input for name and store in names global list 
names.append(input('Enter your name: '))

#tell the user that the game has begun 
print('Our number guessing game has commenced!')


#start the loop user controls for playing again 
again = 'y'

##
 input('Do you want to try again? (y/Y for Yes, anything else for No)')

#start the loop 
while again == 'y':

    #generate a random number between 1 and 100 
    guess_this= random.randint(1,100)
 
    #set accumulator for guessing attempts to 1 
    num_guesses = 1

    #get guess
    attempt = input('Enter your whole number guess between the numbers 1 to 100: ') 

    #if the attempt = guess_this
    if guess_this == attempt