# Day 10 of Replit 100 days of coding challenge
print("Tip Calculator")
print("-----------------------------")

bill = float(input("Total: "))
tip = float(input("Tip percentage: "))
npeople = int(input("# of People: "))

total = bill * (1 + tip/100)
ans = total/npeople
print ("-----------------------------")
print("Total: ", round(total, 2))
print("Each person pays: ", round(ans, 2))