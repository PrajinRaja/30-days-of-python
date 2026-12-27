# Day 1 – Python Notes 🐍

## 1. Variables

A variable is a name used to store a value.

```python
name = "Python"
age = 20
height = 5.8
```

Python automatically identifies the data type of the stored value.

We can check it using `type()`.

```python
print(type(age))  # int
print(type(height))  # float
```

## 2. Lists

A list stores multiple values in one variable.

```python
fruits = ["Apple", "Mango", "Banana"]
```

We can access individual elements using their index.

```python
print(fruits[0])  # Apple
print(fruits[1])  # Mango
```

List indexing starts from 0.

## 3. For Loops

A `for` loop is used to repeat a block of code for each item in a sequence.

```python
for i in range(1, 6):
    print(i)
```

Output:

```text
1
2
3
4
5
```

## 4. The range() Function

`range()` generates a sequence of numbers.

Syntax:

```python
range(start, stop, step)
```

- start: Starting number.
- stop: Ending limit (not included).
- step: Difference between numbers.

Example:

```python
for i in range(1, 11):
    print(i)
```

This prints numbers from 1 to 10.

## 5. Iterating Through Lists

A `for` loop can access each element in a list one by one.

```python
numbers = [10, 20, 30]

for num in numbers:
    print(num)
```

The loop variable `num` receives one list element at a time.

## 6. If Conditions Inside Loops

We can use `if` inside a loop to check conditions for each element.

```python
numbers = [4, 12, 7, 18]

for num in numbers:
    if num > 10:
        print(num)
```

Output:

```text
12
18
```

## 7. Comparison Operators

Comparison operators compare two values.

| Operator | Meaning |
|---|---|
| `==` | Equal to |
| `!=` | Not equal to |
| `>` | Greater than |
| `<` | Less than |
| `>=` | Greater than or equal to |
| `<=` | Less than or equal to |

Example:

```python
print(10 > 5)  # True
print(10 == 5) # False
```

## 8. Modulo Operator (%)

The modulo operator gives the remainder after division.

```python
print(10 % 2)  # 0
print(11 % 2)  # 1
```

To check whether a number is even:

```python
if num % 2 == 0:
    print("Even")
```

## 9. Accumulator Pattern

An accumulator stores and updates a running total.

```python
numbers = [10, 20, 30]

total = 0

for num in numbers:
    total = total + num

print(total)
```

Output:

```text
60
```

`total += num` is shorthand for `total = total + num`.

## 10. Counter Pattern

A counter increases whenever a particular condition is satisfied.

```python
numbers = [2, 5, 8, 11, 14]

count = 0

for num in numbers:
    if num % 2 == 0:
        count = count + 1

print(count)
```

Output:

```text
3
```

The counter increases by one for every even number found.

---

## Day 1 Summary

Today I learned the basics of Python loops, lists, conditions, comparison operators, and the modulo operator.

I also practised using accumulators to calculate totals and counters to count values.

**Next goal:** Strengthen my Python fundamentals through more practice.
