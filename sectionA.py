# 1.(i) Write a Python function named "circle_area" that takes the radius of a circle as a parameter and
# returns the area of the circle. Use the formula: area = π * r^2. (Assume π ≈ 3.14). Test the function with a
#  radius of 4. (5 marks)

def circle_area(radius):
    pie = 3.14
    area = pie * radius ** 2
    return area


print(f"The area of a circle with radius 4 is: {circle_area(4)}")


# create a function that calculates the area of a triangle, the function must take in 2 parameters(base and height)
def area_of_triangle(base,height):
    area = 0.5 * base * height
    return area
result = area_of_triangle(6,7)

print(f"The area of the triangle is: {result:.0f}")


# Create a function that calculates the perimeter of a rectangle
def perimeter_of_rectangle(length , width):
    perimeter = 2*(length + width)
    return perimeter
result = sum
print(perimeter_of_rectangle(5,7))

# 1.(ii) Given a list of integers [4, 7, 2, 9, 12, 15], write a program using a for loop to find the sum of all odd
# numbers and print the result. (5 marks)


# 1.(iii) Write a Python function that takes two numbers as input and returns their sum, difference, product, and quotient.(5 marks)
def calculate_arithmetic(a, b):
    sum = a + b
    difference_result = a - b
    product_result = a * b
    quotient = a/b
    print(f"The sum is {sum},difference is {difference_result}, product is {product_result},quotient{quotient} ")
print(calculate_arithmetic(2,4))


def calculate_arithmetic(a, b):
    sum = a + b
    difference_result = a - b
    product_result = a * b
    quotient = a / b
    return sum,difference_result,product_result,quotient

a = 5
b = 6
# result = calculate_arithmetic
sum_val, diff_val, prod_val, quot_val = calculate_arithmetic(a, b)

print(f"Numbers: {a}, {b}")
print(f"Sum: {sum_val}")
print(f"Difference: {diff_val}")
print(f"Product: {prod_val}")
print(f"Quotient: {quot_val}")


# Program to print numbers from 1 to 100 that are not divisible by 2

# print("Numbers from 1 to 100 that are not divisible by 2:")

# # Iterate through numbers from 1 up to and including 100
# for number in range(1, 101):
#     # Check if the number is not divisible by 2 (i.e., if there is a remainder)
#     if number % 2 != 0:
#         print(number)


# extracting the output from the variable
sum_output,diference_output,product_output,quotient_output = calculate_arithmetic(5,6)
print(f"The sum of the two numbers {a} and {b} is  {sum_output }")
print(f"The diference of the two numbers {a} and {b} is  {diference_output}")
