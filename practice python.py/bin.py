n1="111"
n2="100"
sum=0
j=0
for i in range(len(n1)-1,-1,-1):
    sum+=int(n1[i])*(2**j)
    j+=1

    k=0
    for i in range(len(n2)-1,-1,-1):
        sum+=int(n2[i])*(2**k)
        k+=1
        print(str(bin(sum))[2:j])
                         