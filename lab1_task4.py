#Program to find sum , difference and product of 2 complex numbers
realpart_first = int(input("Enter real part of first number: "))
imgpart_first = int(input("Enter imaginary part of first number: "))
realpart_second = int(input("Enter real part of second number: "))
imgpart_second = int(input("Enter imaginary part of second number: "))


number_first = complex(realpart_first, imgpart_first)
number_second = complex(realpart_second, imgpart_second)


print("\nNumber first:", number_first)
print("Number second:", number_second)


sum_result = number_first + number_second
diff_result = number_first - number_second
product_result = number_first * number_second


print("\nSum:", sum_result)
print("Difference:", diff_result)
print("Product:", product_result)
