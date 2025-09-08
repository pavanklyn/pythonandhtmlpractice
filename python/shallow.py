
import copy
score_board={'score':{'runs':135,'wickets':3,'overs':20.0}}
nitish=copy.copy(score_board)
sravani=copy.copy(score_board)
sravani['score']['runs']+=6
print(score_board)
print(nitish)
print(sravani)
