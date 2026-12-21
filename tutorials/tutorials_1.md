## 1. What is the difference between a list and a tuple?
A list is a mutable datatype whereas tuple is an immutable datatype.

## 2. How do you define a function in Python?
We can define a funtion in python by using following syntax:
```python
def function_name(argument):
    statements
    return statement
```

## 3. Write a for loop to iterate over a list of numbers.
We can iterate over a list of numbers using for loop as following:
```python
lst = [1,2,3,4,5,6]
for i in lst:
    print(i)
```

## 4. How do you handle division by zero in Python?
We can handle division by zero problem in python by using error handling. We can do it as:
```python
try:
    a = 5
    b = 0
    quotient = a/b
    print(quotient)
except ZeroDivisionError:
    print("Can't divide a number by 0")
```
## 5. What is a dictionary in Python?
A dictionary in python is a datatype that is defined by a key and a value. Its example is
```python
dictt = {
    "name": "Safal",
    "address": "Ilam",
    "age": 20
}
```

## 6. Give an example of an f-string.
An example of f-string can be given as:
```python
name = Safal
age = 20
sentence = f"My name is {name} and I'm {age} years old."
```

## 7. Explain the purpose of _ _ init_ _ in a class.
The _ _ init_ _ serves as a constructor for any class as:
```python
class Student:
    def __init__(self, class):
        print("I study at class ", class)

sam = Student(10)       #This prints " I study at class 10 "
```

## 8. How do you comment a single line in Python?
We use '#' symbol to comment a single line in Python. For Example :
```python
# I love coding
```

## 9. What is the difference between == and =?
The '=' is assignment operator used to assign a value to any variables whereas '==' is equality comparison operator which compares two values.
```python
a = 5
print(a)        #Prints 5

print(5==5)     #Prints True
print(5==4)     #Prints False
```

## 10. Write a Python code to check if a number is even or odd.
```python
num = int(input("Enter a number: "))
if num%2 == 0:
    print("Even number")
else:
    print("Odd number")
```

## 11. How many spaces should you use per indentation according to PEP8?
The PEP8 instructs to use 4 spaces per level to maintain indentation.

## 12. What is the difference between append() and extend() in a list?
The _append()_ adds a single element to the end of a list but _extend()_ can be used to add entire iterable to any list event through it adds each element at a time.

## 13. How can you import only one function from a module?
We can import only one function from a module as:
```python
from math import square
```

## 14. Write a lambda function to add two numbers.
```python
add = lambda a,b : a+b
print(add(2,3))
```

## 15. What are *args and **kwargs?
The _*args_ & _**kwargs_ are concept in python which can be used while we don't know the exact number of arguments in a function where _args_ returns the argument as `tuple` whereas _kwargs_ returns as a `dict`.

## 16. Explain the difference between try-except and if-else
The _if-else_ executes certain block of code after checking whether the condition is `True` or `False` but the _try-catch_ keeps execution codes inside `try` block till any `Exception` is raised. If `Exception` is raised and is matched in with exception listed the code in that block runs.

## 17. What is the difference between a list and a tuple?
```python
print(dictt.keys())
```

## 18. What is the use of the pass statement?
The `pass` statement ensures the statement is executed but it doesn't affect any other statement.

## 19. Give an example of a Python constant.
```python
PI = 3.14159
print(PI)
```

## 20. Write a Python program to print the square of each number in a list using a loop.
```python
for i in lst:
    print(i**2)
```