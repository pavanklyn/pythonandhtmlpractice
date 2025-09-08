list1=("apple","orange","apple","banana","jack")
list={}
for x in list1:
 if(x in dict):
    dict[x]+=1
else:
    dict[x]=1
    print(dict)
