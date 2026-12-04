import csv
with open('C:\\Users\\Om pimparkar\\Downloads\\departments.csv', newline='') as file:
    data = csv.reader(file)

    for row in data:
        print(row)