n = int(input())

numbers = sorted(list(map(int, input().split())))

total_actual_numbers = [number for number in range(1, n + 1)]

for number in total_actual_numbers:
    if number in numbers:
        continue
    else:
        print(number)
