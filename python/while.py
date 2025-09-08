#given string is palindrome or not
str = input("Enter a string: ")
op = ""
for j in range(len(str)-1, -1, -1):
    op += str[j]
if op == str:
    print("Palindrome")
else:
    print("Not a palindrome")