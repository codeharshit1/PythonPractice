file = open("sales.txt", "r")
sales = file.readline()
newS = sales.strip().split(" ")
print(newS[2])