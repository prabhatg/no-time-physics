import csv
with open('layers.csv') as src,open('example.csv','w') as dst:
    reader=csv.reader(src)
    writer=csv.writer(dst)
    writer.writerow(next(reader))
    for row in reader:
        if row[2]=='0':writer.writerow(row)
