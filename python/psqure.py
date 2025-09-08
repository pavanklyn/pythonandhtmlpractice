prefect_squres  = []
for i in range(1, 101):
    if int(i**0.5)**2 == i:
        prefect_squres.append(i)
print(prefect_squres)