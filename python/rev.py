#reverse a number using while loop without using string conversion and check if the number is palindrome or not
num = 121
num1 = num
rev = 0
temp = num
while temp > 0:
    rev = rev * 10 + temp % 10
    temp //= 10
if num == rev:
    print(num, "is a palindrome")
else:
    print(num, "is not a palindrome")