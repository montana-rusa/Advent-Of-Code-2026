from pathlib import Path

file = Path(__file__).with_name("input.txt")

data = {}
max1 = 0

file = file.open("r")
for num in file:
    num = int(num.strip())

    if num not in data:
        data[num] = 1
    else:
        data[num] += 1
        if max1 < data[num]:
            max1 = data[num]
            value = num

max2 = 0
for k, v in data.items():
    if max2 <= v and k != value:
          max2 = v
          value2 = k

max3 = 0
for k, v in data.items():
    if max3 <= v and k != value and k != value2 :
         max3 = v
         value3 = k

print(value)
print(value2)
print(value3)
print(value*value2*value3)

#complexity O(N)
    
        

