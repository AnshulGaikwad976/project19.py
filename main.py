def binary_to_decimal(binary):
    decimal = 0
    power = 0

    while binary > 0:
        digit = binary % 10
        decimal = decimal + digit * (2 ** power)
        binary = binary // 10
        power += 1

    return decimal


# Input
binary_number = int(input("Enter a binary number: "))

# Output
print("Decimal value is:", binary_to_decimal(binary_number))