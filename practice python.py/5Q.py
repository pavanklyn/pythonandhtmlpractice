#Division
num3=float(input("enter the divident for division :  "))
num4 = float(input("enter the divisor for division : "))
if num4==0:
    print("error: Dvivision by zero is not allowed.")
else:
    div_result = num3/num4
    print(f"Division:{num3}/{num4}={div_result}"