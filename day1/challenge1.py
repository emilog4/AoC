numbers = {}
num1 = num2 = num3 = 0
num1_count = num2_count = num3_count = 0

least_num1 = least_num2 = least_num3 = 0
least_num1_count = least_num2_count = least_num3_count = 999999




with open("day1/input.txt", "r") as f:
    for line in f:
        cleaned = line.strip()
        if not cleaned:
            continue
        x = int(cleaned)
        numbers[x] = numbers.get(x, 0) + 1

for x, count in numbers.items():
    print(x, count)
    if count >= num1_count:
        num3, num3_count = num2, num2_count
        num2, num2_count = num1, num1_count
        num1, num1_count = x, count
    elif count >= num2_count:
        num3, num3_count = num2, num2_count
        num2, num2_count = x, count
    elif count >= num3_count:
        num3, num3_count = x, count

print("Highest")
print(num1 * num2 * num3)

for x, count in numbers.items():
    if count < least_num1_count:
        least_num3, least_num3_count = least_num2, least_num2_count
        least_num2, least_num2_count = least_num1, least_num1_count
        least_num1, least_num1_count = x, count
    elif count < least_num2_count:
        least_num3,least_num3_count = least_num2, least_num2_count
        least_num2, least_num2_count = x, count
    elif count < least_num3_count:
        least_num3, least_num3_count = x, count


print("Lowest")
print(least_num1 * least_num2 * least_num3)