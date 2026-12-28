
# Day 2 - Python Practice

# 1. Print numbers from 1 to 10 using while loop

x = 1

while x <= 10:
    print(x)
    x = x + 1


# 2. Skip 3 and 6 using continue

numbers = [1, 2, 3, 4, 5, 6, 7, 8]

for i in numbers:
    if i == 3:
        continue
    if i == 6:
        continue
    print(i)


# 3. Stop when the number reaches 7 using break

for x in range(1, 10):
    if x == 7:
        break
    print(x)
