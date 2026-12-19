import csv
import json
import xml.etree.ElementTree as ET

# Create CSV file
students = [
    ["Roll No", "Name", "Marks"],
    [1, "Adarsh", 85],
    [2, "Rahul", 78],
    [3, "Aman", 90],
    [4, "Rohit", 75],
    [5, "Priya", 88],
    [6, "Anjali", 92],
    [7, "Vikas", 69],
    [8, "Neha", 81],
    [9, "Sumit", 73],
    [10, "Pooja", 95]
]

with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(students)

# Read CSV file
student_list = []

with open("students.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        student_list.append(row)

# Convert CSV to JSON
with open("students.json", "w") as file:
    json.dump(student_list, file, indent=4)

# Convert data to XML
root = ET.Element("Students")

for student in student_list:
    student_element = ET.SubElement(root, "Student")

    for key, value in student.items():
        ET.SubElement(student_element, key).text = value

tree = ET.ElementTree(root)
tree.write("students.xml", encoding="utf-8", xml_declaration=True)

# Create HTML report
with open("report.html", "w") as file:
    file.write("<html><body>")
    file.write("<h2>Student Records</h2>")
    file.write("<table border='1'>")

    file.write("<tr><th>Roll No</th><th>Name</th><th>Marks</th></tr>")

    for student in student_list:
        file.write(
            "<tr><td>" + student["Roll No"] +
            "</td><td>" + student["Name"] +
            "</td><td>" + student["Marks"] +
            "</td></tr>"
        )

    file.write("</table></body></html>")

print("CSV to JSON and XML conversion completed!")
print("Total Students:", len(student_list))
print("Files created: students.csv, students.json, students.xml, report.html")
