#Level 1: 
#1) Check whether a number is even or odd
Number = int(input("Input a number: "))
Divisor = 2
Remainder = Number % Divisor

if Remainder == 0:
    print ("This number is even")
else:
    print ("This Number is odd")


#2) Check whether a number is positive or negative
Digit = int(input("Input a digit: "))

if Digit >= 0:
    print ("This digit is positive")
else:
    print ("This number is negative")

#3) Check whether someone is old enough to vote.
Name = input ("What's your name?: ")
Age = int(input("What's your age?: "))

if Age >= 18: 
    print (Name," is old enough to vote")
else:
    print (Name," is not old enough to vote")


#Level 2: 
#1) Turn a numeric score into a letter grade. 
Names = input("What's your name?: ")
Grade = int(input("What's your grade?: "))

if Grade == 100 and Grade >= 80:
    print (Grade, " = A")
elif Grade >=70 and Grade < 80:
        print (Grade, " = B")
elif Grade >=60 and Grade < 70:
        print (Grade,  " = C")
elif Grade >=50 and Grade < 60:
        print (Grade, " = D")
elif Grade >=45 and Grade < 50:
        print (Grade, " = E")
else:
    print (Grade, ": = F")

#2) Print the larger of two numbers. 
Number_1 = int(input("Input a value: "))
Number_2 = int(input("input a value: "))

if Number_1 > Number_2:
    print (Number_1)
else:
    print (Number_2)

#3) Check whether a password is at least eight characters long.
ID = input("Input your name: ")
Password = input("Input your password: ")

if len(Password) >= 8:
    print (Password)
else:
    print ("Passwod must be 8 characters")


#Level 3: 
#1) Check whether a year is a leap year. 
year = int(input("Input the year: "))
leap_year = year % 4, year % 400

if leap_year == 0 or (leap_year % 100 != 0):
    print (year, " is a leap year")
else:
    print (year, " is not a leap year")

#2) Apply a shipping fee only when an order is below a set amount. 
Order_price = float(input("Input the order price: "))

if Order_price > 25:
    Shipping_fee = 0.2 * Order_price
    Total_price = Order_price + Shipping_fee

    print(Total_price," is the fee after adding shipping fee")
else:
    print(Order_price)
print ("Shipping Price is 2 percent of the Order Price")
print ("Shipping fee is added if the Order Price is above $25")

#3) Make a three-option menu that responds to the user’s choice.
print ("Welcome to Rice dey make Belle FulL")
print ("What type of rice will you love to have, White rice or Jollof Rice?")
Food_choice_1 = input("Input rice type: ").lower()

if Food_choice_1 == white rice:
    print ("Side dish: Beans or Plantain")
    Side_dish_1 = input ("Input side dish: ").lower()
    if Side_dish_1 == beans:
        print ("What type of topping: Chicken, Beef, Goat meat, Fish, or Ponmo")
        Topping_1 = input("Input topping: ").lower()
        print (Food_choice_1, ", ", Side_dish_1, ", and ", Topping_1)

    if Side_dish = plantain:
        print ("What type of topping: Chicken, Beef, Goat meat, Fish, or Ponmo")
        Topping_2 = input("Input topping: ").lower()
        print (Food_choice_1, ", ", Side_dish_1, ", and ", Topping_2)

    else:
        print (Food_choice_1," and Stew")
if Food_Choice_1 == jollof rice:
    print ("Side dish: Fried Rice or Plantain")
    Side_dish_2 = input ("Input your side dish: ").lower()
    if Side_dish_2 == fried rice:
        print ("What type of topping: Chicken, Beef, Goat Meat, Fish, or Ponmo")
        Topping_3 = input ("Input your topping: ").lower()
        print (Food_Choice_1, ", ", Side_dish_2, ", and ", Topping_3)
    if Side_dish_2 == plantain: 
        print (" What type of topping: Chicken, Beef, goat Meat, Fish, or Ponmo")
        topping_4 = input ("Input topping: ").lower()
        print (Food_choice_1, ", ", Side_dish_2, "' and ", Topping_4)

    else:
        print(Food_choice_1 " alone")
else:
    print ("We only sell rice here, please check our catalogue for what's available")
print ("Thanks for your patronage")