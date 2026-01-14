# Python script to multiply a number by 10

# Get input from user
number = input("Enter a number: ")

# Convert to float to handle both integers and decimals
try:
    number = float(number)
    result = number * 10
    print(f"The result is: {result}")
except ValueError:
    print("Error: Please enter a valid number")
