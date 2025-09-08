list=[1,2,3,4,5,6,7,8,9,10]
count1=0
count2=0
count3=0
for num in list:
    if num % 2==0:
        count1 += 1
    elif num !=3:
        count3 += 1
    else:
        count2 += 1
print("Even numbers:", count1)  
print("Odd numbers:", count2)
# This code counts even and odd numbers in a list.
