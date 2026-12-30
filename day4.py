#Level 1:
#1. Print number 1 through 10
for i in range (1,11):
    print (i)

#2. Print even numbers form 2 through 20
for even in range (2,21,2):
    print (even)

#3. Count down from 10 to 1
for count in range (10,0,-1):
    print (count)


#Level 2:
#1. Add all number from 1 to the number the user enters
n = int(input("Input a number: "))

total = 0
for add in range (1, n + 1):
    total += add
print ("the sum of 1 to the",n, " is ",total)

#2. Print a multiplication table for a chosen number
num = int(input("Input a value: "))

for prd in range(1, 11):
    print(f"{num} x {prd} = {num * prd}")

#3. Count the vowels in a a word using a loop
word = input ("Input a word: ").lower()

vowel_count = 0
for char in word:
    if char in "aeiou":
        vowel_count += 1

print ("The word ", word, " has ", vowel_count, " vowel(s)")


#Level 3:
#1. Check whether a number is prime
n = int(input("Enter a number: "))

if n < 2:
    print(f"{n} is not prime.")
else:
    is_prime = True
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            is_prime = False
            break

    if is_prime:
        print(f"{n} is prime.")
    else:
        print(f"{n} is not prime.")

#2. Print “Fizz” for multiples of 3, “Buzz” for multiples of 5, and “FizzBuzz” for both.
for i in range(1, 101):
    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)

#3. Three attempts to guess a fixed secret number
secret = 7
attempts = 3

for attempt in range(1, attempts + 1):
    guess = int(input(f"Attempt {attempt}/{attempts} — guess the number: "))

    if guess == secret:
        print("Correct! You win!")
        break
    elif guess < secret:
        print("Too low.")
    else:
        print("Too high.")
else:
    # This runs only if the loop finishes without a break
    print(f"Out of attempts! The secret number was {secret}.")