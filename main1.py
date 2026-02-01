# create a y loop that prints the numbers from 1 to qo

number = 1 
while number <= 10:
    print(number)
    number += 1 

#if we want to print "Done!" aftwe the loop finishes
print("Done!")

#receive numbers from user input
#until they enter -1, then print 
#the average of all entered numbers


user_input = input("Enter a number (-1 to stop):")
total = 0
count = 0

number=1
while number<=5:
    print(number)
    number+=1
    print("Done")

number=int (input("Enter a number (-1 to stop):"))
total = 0
count = 0

while number!=-1:
    number=int(input ("Enter a number (Enter -1 to stop):"))
    if number!=-1:
        print("You entered:", number)

if count >0:
    average=total/count
    

total = 0
count = 0
while True:
    user_input = int(input("Enter a number (-1 to finish):"))
    if user_input == -1:
        break
    total += user_input
    count += 1

print("Average:",total / count if count >0 else 0)

#we want to add all numbers in to an array
#until the user enters -1
#also we only add numbers greater than 0
#finally we print the average of the numbers in the array 

numbers = []     # array to store valid numbers

while True:
    user_input = int(input("Enter a number (-1 to finish): "))

    if user_input == -1:
        break

    if user_input > 0:       # only add numbers greater than 0
        numbers.append(user_input)

# Calculate average
if len(numbers) > 0:
    average = sum(numbers) / len(numbers)
else:
    average = 0

print("Numbers entered:", numbers)
print("Average:", average)
    