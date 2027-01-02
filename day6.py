#Level 1
#1. Create a list of 5 foods and print it
food = ["Rice","Yam","Bread","Cake","Beans"]
print(food)

#2. Add an item to the list
food.append("Melon")
print(food)

#3. Print each item in a list
for eat in food:
    print(eat)

#Level 2
#1. Find the smallest and largest numbers in a list
numbers = [21,12,123,4,52,76,17,38,49,110]
print(min(numbers),max(numbers))

#2.Calculate the average of a list of numbers
numbers_avg = (sum(numbers)/ len(numbers))
print(numbers_avg)

#3. Ask whether a chosen item is in a list
number = int(input("Input a number: "))
if number in numbers:
    print(number," is present in the list")
else:
    print(number," isn't in the list")


#Level 3
#1. Find the second largest number in a list
numbers_1 = [12,32,43,543,67,34,6,353446,4642,43,3,456]
numbers_1.sort()
print(numbers_1[-2])

#2. Print only the numbers above the list's average
numbers_1_avg = (sum(numbers_1)/ len(numbers_1))
for x in numbers_1:
    if x > numbers_1_avg:
       print(x)

#3. Let the user add three tasks, then display the list
tasks = [
input("Input your first task: "),
input("Input your second task: "),
input("Input your third task: "),
]

print(tasks)