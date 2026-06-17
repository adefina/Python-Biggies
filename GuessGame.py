#This program is a guessing game in which the user guesses until they guess the
#correct number, and then asks if the user wants to play again. 

#import the random module 
import random 

#create empty list for names global list 
games_history_names = [] 

#create empty list for guesses global list 
games_history_guesses = []


#create the main function
def main():

    #create output function 
    def display_scores(): 

        #create read_history function
        def read_history(): 

                #Open and read the file referencing the history of players and their guesses 
                open_history = open('history.txt','r')

                #store read to all_lines
                all_lines = open_history.readlines()

                #add every other line beginning from 0 to the names list
                for line in range(0, len(all_lines), 2): 

                    #add the data from the file to games_history_names 
                    games_history_names.append(all_lines[line].rstrip('\n'))

                #add every other line beginning from 1 to the guesses list
                for line in range(1, len(all_lines), 2): 

                    #add the date from the file to games_history_guesses 
                    games_history_guesses.append(all_lines[line].rstrip('\n'))

        #call function to execute 
        read_history()

        #create title for the leaderboard formatting
        print('Name     Guesses')
        #create header and data separator for heading
        print('---------------')

        #loop for every item between index 0 and the length of the list
        for i in range(0,len(games_history_names)):

                #Display each leader in board on a new line separated by tab between name and score
                print(f'{games_history_names[i]}\t{games_history_guesses[i]}')

    #call function to execute
    display_scores()

    #Get the user input for name and store in names global list 
    player_name = input('Please enter your name: ')

    #start the repeat_game function
    def repeat_game():

                #start the loop user controls for playing again 
                again = 'y' 

                #start the loop with correct options for input
                while again in ['y','Y']:
                    #set accumulator for num_guesses 
                    num_guesses = 1

                    #variable guess_this will hold the random number system picks between 1 and 100
                    guess_this = random.randint(1,100)

                    #variable attempt will store number input from user's guess
                    attempt = int(input('Guess an integer number between 1 and 100: '))

                    #set correct guess to Boolean value, and start loop while guess is false
                    correct_guess = False
                    #loop while the attempt is not the correct guess 
                    while not correct_guess:

                                #if attempt is too high
                                if  attempt > guess_this:
                                        #add one to accumulator for guess count
                                        num_guesses += 1

                                        #tell user guess is too high
                                        print('Your guess is too high')

                                        #get another guess
                                        attempt = int(input('Guess an integer number between 1 and 100: '))
                                #if the guess is too low
                                elif attempt < guess_this:

                                        #tell user guess is too low
                                        print('Your guess is too low')

                                        #add one to accumulator for guess count
                                        num_guesses += 1

                                        #get another guess
                                        attempt = int(input('Guess an integer number between 1 and 100: '))
                                #else the correct answer has been guessed
                                else:
                                    #boolean is true which ends the loop
                                    correct_guess = True
                                    #display message that guess was correct
                                    print('Congratulations - you are right!')
                                    #display the number of guesses to get the correct answer
                                    print(f'Number of guesses: {num_guesses}')
                                    #ask if they want to play again
                                    again = input('Would you like to play again (y/n)?')
                                    #loop while again response is not expected in y or n characters
                                    while again not in ['y','Y','n','N']:
                                        #display to user that the option they selected is not expected
                                        print('Not a valid entry, Y/y or N/n')
                                        #ask for correct user input from only possible options
                                        again = input('Would you like to play again (y/n)?')

                    #create function for store_name to txt file passing arguments for name and guess
                    def store_name(player_name,num_guesses):
                        #open history file in append mode
                        open_history = open('history.txt','a')

                        #add a new line
                        open_history.write('\n')

                        #write name to history file (already string)
                        open_history.write((player_name)+'\n')

                        #write score to history file as string
                        open_history.write(str(num_guesses))
 
                        #close the file
                        open_history.close()

                    #call the function to execute, passing the arguments
                    store_name(player_name, num_guesses)

    #call and execute function
    repeat_game()

#call main function
main()




        

    
