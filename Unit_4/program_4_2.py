
import csv
import json
import xml.etree.ElementTree as ET
import os

# Get current folder path
folder = os.path.dirname(os.path.abspath(__file__))

# Read CSV file
student_list = []

with open(os.path.join(folder, "students.csv"), "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        student_list.append(row)

# Convert CSV to JSON
with open(os.path.join(folder, "students.json"), "w") as file:
    json.dump(student_list, file, indent=4)

# Convert CSV to XML
root = ET.Element("Students")

for student in student_list:
    student_element = ET.SubElement(root, "Student")

    ET.SubElement(student_element, "RollNo").text = student["Roll No"]
    ET.SubElement(student_element, "Name").text = student["Name"]
    ET.SubElement(student_element, "Marks").text = student["Marks"]

tree = ET.ElementTree(root)
tree.write(
    os.path.join(folder, "students.xml"),
    encoding="utf-8",
    xml_declaration=True
)

# Generate HTML report
with open(os.path.join(folder, "report.html"), "w") as file:
    file.write("<html><head><title>Student Report</title></head><body>")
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
print("JSON file created successfully!")
print("XML file created successfully!")
print("HTML report created successfully!")
