number = input("Enter a number: ")
digit_count = 0
for ch in number:
    if ch in "0123456789":
        digit_count += 1
print("Number of digits:", digit_count)
