#Open data.csv
file = open("data.csv", "r")
lines = file.readlines()
file.close()
#read all rows
#identify header
header = lines[0].strip().split(",")
rows = lines[1:]
#identify "Marks" and "Name"
marks_index = header.index("Marks")
name_index = header.index("Name")
#Handles missing values
missing_values = ["", "NA", "null", "NULL", "None"]


marks = []
names = []
missing_count = 0

for row in rows:
    values = row.strip().split(",")

    mark = values[marks_index]
    name = values[name_index]

    if mark in missing_values:
        missing_count += 1
    else:
        marks.append(float(mark))

    if name not in missing_values:
        names.append(name)
#Calculates staticis
import numpy as np

mean = np.mean(marks)
median = np.median(marks) 
std = np.std(marks)
#Count frequency
frequency = {}

for name in names:
    if name in frequency:
        frequency[name] += 1
    else:
        frequency[name] = 1
#Write output to summary_report.txt
report = open("summary_report.txt", "w")

report.write(f"Column Analyzed: Marks\n")
report.write(f"Total Records: {len(rows)}\n")
report.write(f"Missing Values: {missing_count}\n")
report.write(f"Mean: {mean}\n")
report.write(f"Median: {median}\n")
report.write(f"Standard Deviation: {std}\n\n")

report.write("Name Frequency:\n")
for name, count in frequency.items():
    report.write(f"{name} - {count}\n")

report.close()

