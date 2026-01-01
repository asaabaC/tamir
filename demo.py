# Simple Multiplication Table Program
# Great for beginners learning input, loops, and f-strings

# Ask the user for a number
number = int(input("Enter a number to see its multiplication table: "))

# Print the header
print(f"\nMultiplication Table for {number}:\n")

# Loop from 1 to 10 and print each line
for i in range(1, 11):
    print(f"{number} x {i} = {number * i}")

# Fun ending message
print("\nThanks for using the program!")