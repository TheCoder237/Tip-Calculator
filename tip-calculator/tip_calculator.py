print("Tip Calculator")
print("-----------------------------")

bill = float(input("Total Bill: "))
tip = float(input("Tip percentage: "))
npeople = int(input("Number of People: "))

total = bill * (1 + tip/100)
ans = total/npeople

print ("-----------------------------")
print("Total Bill: ", round(total, 2))
print("Each person pays: ", round(ans, 2))