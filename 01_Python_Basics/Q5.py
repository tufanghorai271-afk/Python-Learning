n = int(input("Enter a number: "))

table = [n * i for i in range(1, 11)]

with open("Tables.txt", "w") as f:
    for value in table:
        f.write(str(value) + "\n")

print("Table saved successfully")