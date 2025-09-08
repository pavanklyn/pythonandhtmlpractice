# my_string = "pavan"
# x = 0
# for i in my_string:
#     x = x + 1
#     print(my_string[0:x])
        

x=5
n = 5
for i in range(1, n+1):
    for j in range(1, x+1):
        if j <= n - i:
            print("*", end="")
        else:
            print("", end="")
    print() 