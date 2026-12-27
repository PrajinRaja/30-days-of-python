
# Day 1 - Python Practice

# 1. Print numbers from 1 to 10
for i in range(1, 11):
    print(i)


# 2. Print even numbers from 1 to 20
for i in range(1, 21):
    if i % 2 == 0:
        print(i)


# 3. Multiplication table
num = int(input("Enter a number: "))

for i in range(1, 13):
    print(num, "x", i, "=", num * i)


# 4. Loop through a list
fruits = ["Apple", "Mango", "Banana", "Orange"]

for fruit in fruits:
    print(fruit)


# 5. Add 10 to every number
numbers = [5, 10, 15, 20, 25]

for i in numbers:
    print(i + 10)


# 6. Print numbers greater than 10
numbers = [4, 12, 7, 18, 3, 25, 9]

for i in numbers:
    if i > 10:
        print(i)


# 7. Calculate the sum of a list
numbers = [10, 20, 30, 40, 50]

total = 0

for i in numbers:
    total = total + i

print("Total:", total)


# 8. Count even numbers
numbers = [2, 5, 8, 11, 14, 17, 20]

count = 0

for i in numbers:
    if i % 2 == 0:
        count = count + 1

print("Even numbers count:", count)
