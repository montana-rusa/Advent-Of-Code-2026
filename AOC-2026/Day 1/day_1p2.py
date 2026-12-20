from pathlib import Path

file = Path(__file__).with_name("input.txt")

data = {}
max1 = 2000

file = file.open("r")
for num in file:
    num = int(num.strip())

    if num not in data:
        data[num] = 1
    else:
        data[num] += 1

max1 = 2000
for k, v in data.items():
    if max1 >= v :
          max1 = v
          value1 = k

max2 = 2000
for k, v in data.items():
    if max2 >= v and k != value1:
          max2 = v
          value2 = k

max3 = 2000
for k, v in data.items():
    if max3 >= v and k != value1 and k != value2 :
         max3 = v
         value3 = k

print(value1)
print(value2)
print(value3)
print(value1*value2*value3)

#complexity O(N)
    
        

