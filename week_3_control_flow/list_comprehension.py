# is a compact syntax t=for creating a list of evaluating an expression for each element in an itrerable(list or range)
#  Example: Get even numbers from a list using list comprehension
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even_numbers = [num for num in numbers if num % 2 == 0]
print(even_numbers)

# cubic = []
# for number in range(10):
#     cubic.append(number ** 3)

# list comprehesion
cubic = [number**3 for number in range(10)]
print(cubic)


# list comprehesion with a condition to create a list of divisible number by 4 in the range of 100
divisible_by_four = [x for x in range(100) if x % 4 == 0]
print(divisible_by_four)
