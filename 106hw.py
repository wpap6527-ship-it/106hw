decimal = int(input("Enter a decimal number: "))

binary = ""  # To store the binary digits
temp = decimal  # Copy of the number for processing

# Outer loop: runs once to convert the number
while temp > 0:
    remainder = temp % 2
    binary = str(remainder) + binary  # Build binary string
    temp = temp // 2
    
    # Inner loop: optional (just for demonstration of nested loop)
    for i in range(1):
        pass  # Does nothing, just shows a nested loop structure

print("binary number of this decimmal number is", binary)