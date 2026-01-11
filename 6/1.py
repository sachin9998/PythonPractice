a = 10

if (a < 10):
    print("Yes")
else: 
    print("No")
    
names = ["A", "B", "C"]

for i, name in enumerate(names):
    print(i, name)

names = ["A", "B"]
marks = [90, 85]

for n, m in zip(names, marks):
    print(n, m)
    
n = int(input("Enter a number: "))

for i in range(1, 11):
    print(f"{n} x {i} = {n * i}")

