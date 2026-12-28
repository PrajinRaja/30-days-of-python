# Day 2 - Python Notes

## 1. While Loop
A while loop executes repeatedly as long as its condition is True.

```python
x = 1

while x <= 5:
    print(x)
    x = x + 1
```

## 2. For Loop vs While Loop
- For loop: Used to iterate through a sequence or a known range.
- While loop: Used when repetition depends on a condition.

## 3. Break
The break statement immediately stops the entire loop.

## 4. Continue
The continue statement skips the current iteration and moves to the next iteration.

## 5. Infinite Loop
An infinite loop occurs when the loop condition never becomes False.

Example: Forgetting to update the variable in a while loop.

## 6. Loop Variable
In a for loop, the loop variable represents the current item.

Example:
```python
numbers = [1, 2, 3]

for i in numbers:
    print(i)
```

Here, `numbers` is the complete list, while `i` holds the current element.
