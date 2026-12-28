#Level 1: 
# 1) Print a greeting. 
print("Hi, I'm Stacy")

# 2) Print your name on one line and your city on another. 
print("Stacy")
print("Oklahoma")

# 3) Store your name in a variable and print it.
Name = "Stacy"
print (Name)

#Level 2: 
# 1) Ask for a name and greet the person. 
Name = input("What's your name: ")
print("Hi ", Name)

# 2) Ask for a name and favorite food, then print both. 
Name = input("WHat's your name?: ")
Food = input("What's your favourite food?: ")
print (Name, " best food is ", Food)

# 3) Ask for two numbers and print their sum.
No_1 = int(input("Input first number: "))
No_2 = int(input("Input second number: "))
Sum_Total = No_1 + No_2
print (Sum_Total)



#Level 3: 
#1) Ask for an age and print the age next year.
Age = int(input("What's your age?: "))
Age_Nextyear = Age+1
print(Age_Nextyear)

#2) Ask for an item price and quantity, then print the total.
Item_Price = int(input ("What's the item price?: "))
Quantity = int(input("How many did you purchase?: "))
Total = Item_Price * Quantity
print ("The total price of what she bought is ", Total, "Naira")


#3) Print a simple receipt with a customer name, item, and total.
customer = input("Customer name: ")
item = input("Item: ")
total = float(input("Total: "))

receipt = {
    "customer": customer,
    "item": item,
    "total": total
}

print()
print("===== RECEIPT =====")
print("Customer:", receipt["customer"])
print("Item:", receipt["item"])
print("Total: $", receipt["total"])
print("===================")