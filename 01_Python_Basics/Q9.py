with open("file1.txt", "rb") as f1:
    data1 = f1.read()

with open("file2.txt", "rb") as f2:
    data2 = f2.read()

if data1 == data2:
    print("Files are identical")
else:
    print("Files are different")