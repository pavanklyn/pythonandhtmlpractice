def sum_numbers(x):
    total = 0
    for n in range(1, x + 1):
        total += n
    return total
print(sum_numbers(10))  # Output: 55