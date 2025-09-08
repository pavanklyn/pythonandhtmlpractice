s=input("Enter a string: ")
res=s[0]
count=1
for i in range(1,len(s)):
    if s[i]==s[i-1]:
        count+=1
        if count<3:
            res+=s[i]
        else:
                count = 1
                res+=s[i]
                print(res)
