#Level 1: 
#1) Add two numbers.
x = int(input("Input any number: ")) 
y = int(input("Input another: "))
Sum = x + y
print (Sum)

# 2) Subtract one number from another.
a = int(input("Input a number: "))
b = int(input("Input another: "))
Difference = a - b
print (Difference)

# 3) Multiply two numbers.
c = int(input("Input your value: "))
d = int(input("Input another: "))
Product = c * d
print (Product)

#Level 2:
#1. Divide two numbers
e = int(input("Input your value: "))
f = int(input("Input another: "))
if f == 0:
    print ("Error: cannot divide by zero")
else:
    Division = e/f
    print(Division)

#2. Find the remainder after dividing
g = int(input("Input a value: "))
h = int(input("Input another: "))

if h == 0:
    print("Error: cannot divide by zero")
else:
    Remainder = g % h
    print("Remainder:", Remainder)

#3. Convert Minutes to seconds
Minutes = int(input("Minutes: "))
Seconds = Minutes * 60
print (Minutes, "minutes is ", Seconds, "seconds")

#Level3
#1. Calculate a restaurant bill with a tip
Food_1_bill = float(input("Input food 1 bill: "))
Food_2_bill = float(input("Input food 2 bill: "))
Food_3_bill = float(input("Input food 3 bill: "))
Tip = 0.2 * (Food_1_bill + Food_2_bill + Food_3_bill)
Total = Food_1_bill + Food_2_bill + Food_3_bill + Tip

Bill = {
    "Food 1 bill": Food_1_bill,
    "Food 2 bill": Food_2_bill,
    "Food 3 bill": Food_3_bill,
    "Tip": Tip,
    "Total": Total
}

print("======BILL======")
print("Food 1 bill", Bill["Food 1 bill"])
print("Food 2 bill", Bill["Food 2 bill"])
print("Food 3 bill", Bill["Food 3 bill"])
print("Tip", Bill["Tip"])
print("Total", Bill["Total"])
print("================")

#2. Split a bill equally amongst 3 people
Stephen_bill = Total/3
Wells_bill = Total/3
Angel_bill = Total/3
print(Stephen_bill)
print(Wells_bill)
print(Angel_bill)

#3. Convert a distance from kilometres to miles
Road_journey = int(input("Distance of the journey: "))
Miles = Road_journey/1.60934
print ("The journey is ", Miles, "miles long")