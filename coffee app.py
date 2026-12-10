#Welocome the customer.
#create menu list.
menu = ["Espresso","Latte","Cappuccino"]

#print greetings and menu.
print("Welcome to oue Coffee Shop")
print("Our Menu:",menu)

#take the order from the customer.
choice = input("Enter the coffee name you want to order: ")

#check the order and print the bill.
if choice == "Espresso":
    print("That will be ₹120.Your Espresso is now brewing!")
elif choice == "Latte":
    print("That will be ₹150. Your Latte is getting ready!")
elif choice == "Cappuccino":
    print("That will be ₹180.Your Cappuccino is on the way!")
#FALLBACK: the order is not in the menu and the statements above would not work.
else:
    print("Sorry,that coffee is not available.")
#Quest 1 complete.
