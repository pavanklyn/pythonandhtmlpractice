#given a string is palindrome or not using while loop
str = input("Enter a string: ")
op = ""
j = len(str) - 1 # Initialize j to the last index
while j >= 0:  # Loop until j is less than 0
    op += str[j]
    j -= 1
if op == str:
    print("Palindrome")
else:
    print("Not a palindrome")