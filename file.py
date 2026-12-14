numbers = []

count = int(input("How many numbers? "))
for i in range(count):
    value = float(input("Enter number " + str(i + 1) + ": "))
    numbers.append(value)

def average_list(values):
    total = 0
    for v in values:
        total = total + v
    if len(values) == 0:
        return 0
    return total / len(values)

result = average_list(numbers)
print("The average is", result)