file = open("practice.txt", "r")

data = {}
max = 0

for num in file():
    num = int(num.strip())
    print(f"{max}: {str(num)}")

