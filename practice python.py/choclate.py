Amount=50
Total_Chocolate= Amount
Wrappers=Amount
while Wrappers>=3:
    Extra=Wrappers//3
    Total_Chocolate+=Extra
    Wrappers=Wrappers%3+Extra
print(Total_Chocolate)