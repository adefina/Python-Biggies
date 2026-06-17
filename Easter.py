# This program asks for a year from the user and calculates the date of Easter for 
# any year in the 20th or 21st centuries for Western dates 

# Ask for user to enter a positive year between 1900 and 2099
inputYear = int(input('Enter a year between 1900 to 2099. Enter any other year to end: ')) 

# Make valueD inputYear - 1900
valueD = inputYear - 1900 

# Start Loop, end process if negative number is entered 
while valueD > 0 and inputYear < 2099: 

	# valueR as remainder of valueD divided by 19 
	valueR = valueD % 19

	# valueP as whole number result of division
	valueP = ((7 * valueR) + 1) // 19

	# valueS as remainder of division
	valueS = ((11 * valueR) + 4 - valueP) % 29

	# valueQ as whole number result of division
	valueQ = valueD // 4

	# valueT as remainder of division
	valueT = (valueD + valueQ + 31 - valueS) % 7

	# Date of Easter is positive, negative, or zero
	easterDate = int(25 - valueS - valueT)

	# if result of process is positive, Easter is in April during inputYear on easterDate
	if easterDate > 0 : 
		# Display the easter date 
		print(f'(Western) Easter Sunday - {easterDate} April, {inputYear}.')
	# if result is 0, March 31 (31-0)
	elif easterDate == 0: 
		# Display the easter date
		print(f'(Western) Easter Sunday - {31 - easterDate} March, {inputYear}.')
	# if result of process is negative, Easter is on March 31+ easterDate
	else: 
		# Display calculated easter date, adding in consideration of negative result
		print(f'(Western) Easter Sunday - {31 + easterDate} March, {inputYear}.')
	# Ask for another entry
	inputYear = int(input('Enter a year between 1900 to 2099. Enter any other year to end: '))
	# Recalculate valueD to make sure it is within parameters and start again
	valueD = inputYear - 1900

# If criteria is not met, end program
print('Bye...')
