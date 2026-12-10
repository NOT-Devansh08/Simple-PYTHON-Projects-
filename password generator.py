#TAKE INPUTS FROM THE USER.
name = input("Enter your name: ")
year = input("Enter your birth year: ")
symbol = input("Enter a special character: ")

#Capitalise the first letter and grab a slice of the name.
modified_name = name.capitalize()
name_slice = modified_name[0:3] #Takes first 3 letters.
#adding uniqueness to the name.
name_len = str(len(name))

#combining everything to make the password.
password = name_slice + symbol + year + name_len
print("Your password generated is:",password)

#Quest2 complete
