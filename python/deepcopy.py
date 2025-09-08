import copy
pubg={'score':{'kills':0,'health':100}}
shanmuk=copy.deepcopy(pubg)
tarun=copy.deepcopy(pubg)
naveen=copy.deepcopy(pubg)
abdul=copy.deepcopy(pubg)
shanmuk['score']['kills']+=5
tarun['score']['kills']-=25
print(pubg)
print(shanmuk)
print(tarun)
print(naveen)
print(abdul)