import random
import string

def generate_strong_password(length):
    #Define all possible character sets
    letters=string.ascii_letters #a-z and A-z
    numbers=string.digits #0-9
    symbols=string.punctuation #!,@,#,%,$,etc.
    #Combine all characters into one pool
    all_characters=letters+numbers+symbols

    #1.Start by ensuring the password has at least one of each type for strength
    password_list=[]
    password_list.append(random.choice(letters))
    password_list.append(random.choice(numbers))
    password_list.append(random.choice(symbols))
    
    #2.Fill the remaining length with random choices from the combined pool
    remaining_length=length-3
    for i in range(remaining_length):
        password_list.append(random.choice(all_characters))
    
    #3.Shuffle the list to randomize the position of the required characters
    random.shuffle(password_list)

    #4.Convert the list of characters back into a single string and return it
    return"".join(password_list)

#------Main Execution Block-------
#Try-Except block for error handling
try:
    #User input-indented inside the try block 
    desired_length=int(input("Enter the desired password length(minimum 8 for security):"))
    #if-else block for conditional checking -Indented inside the try block
    if desired_length<8:
        #Indented inside the if block
        print("For Better Security,the length must be at least 8 characters.")
    else:
        #Indented inside the else block
        new_password=generate_strong_password(desired_length)
        print("\nYour Generated password is:**"+new_password+"**")

        #Handling non-integer input-Indented inside the except block
except ValueError:
    print("Invalid input,Please enter a valid number.")

