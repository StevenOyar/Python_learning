# a block of code designed to perform a specific task.

# the function is defined once and can be used in multiple throughtout the code.

def greet(name):
    """Greet a person by their name."""
    return f"Hello, {name}"

# funtion call
name = str(input("write your name: "))
print(greet(name))



def factorial(x):
    if x == 1:
        return 1
    return x * factorial(x-1)

print(factorial(10))