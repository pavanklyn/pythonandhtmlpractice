#create a list of perfect numbers from 1 to 50 renge usingcomprehension
perfect_numbers = [num for num in range(1, 51) if num == sum    
(divisor for divisor in range(1, num) if num % divisor == 0)]
print(perfect_numbers)