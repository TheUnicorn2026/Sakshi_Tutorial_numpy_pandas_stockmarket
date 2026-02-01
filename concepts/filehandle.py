import csv

with open("demo.csv", "r") as f:
    content = f.read()
    for row in content:
        print (row)

with open("demo.csv", "a") as f:   #for append data in csv file use "a" otherwise use "w"
    data=input("enter data:")
    f.write(data)


with open("demo.csv") as f:
    for line in f:
        print(line.strip())  # remove space from starting and end point


try:
    with open("dem.csv") as f:
        print(f.read())
except FileNotFoundError:
    print("File not found")