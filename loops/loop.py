for i in range(1, 101):
    print(i)
    
i = 100

while i >= 1:
    print(i)
    i -= 1
    
for i in range(2, 51, 2):
    print(i)
    
num = int(input("Enter a number: "))

for i in range(1, 11):
    print(num, "x", i, "=", num * i)
    
n = int(input("Enter N: "))
total = 0

for i in range(1, n + 1):
    total += i

print("Sum =", total)

for i in range(1, 21):
    if i == 15:
        break

    if i % 3 == 0:
        continue

    print(i)
    
employees = [101, 102, 103, 104, 105]

search_id = int(input("Enter employee ID: "))

for emp in employees:
    if emp == search_id:
        print("Employee ID found")
        break
else:
    print("Employee ID not found")