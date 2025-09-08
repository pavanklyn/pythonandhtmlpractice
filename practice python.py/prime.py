#prim number
n=int(input("enter the number"))
def isprime(n):
 if n<=1:
   return False
 for i in range (2,n):
    if n%i==0:
      return False
 return True
n1=int(input())
n2=int(input())
count=0
for i  in range(n1,n2+1):
  if  prime(i):
   C+=1
print(c)
