import os
from datetime import datetime

log_file = "server.log"
report_file = "report.txt"
audit_file = "audit.txt"

# Read log file
info_count = 0
error_count = 0
warning_count = 0

with open(log_file, "r") as file:
    lines = file.readlines()

    for line in lines:
        if "INFO" in line:
            info_count += 1
        elif "ERROR" in line:
            error_count += 1
        elif "WARNING" in line:
            warning_count += 1

# Generate report
with open(report_file, "w") as file:
    file.write("SERVER LOG ANALYSIS REPORT\n")
    file.write("-------------------------\n")
    file.write("Total Lines: " + str(len(lines)) + "\n")
    file.write("INFO Messages: " + str(info_count) + "\n")
    file.write("ERROR Messages: " + str(error_count) + "\n")
    file.write("WARNING Messages: " + str(warning_count) + "\n")

# Generate audit
with open(audit_file, "a") as file:
    file.write("Analysis performed at: ")
    file.write(str(datetime.now()) + "\n")

print("Log analysis completed successfully!")
print("Total Lines:", len(lines))
print("INFO:", info_count)
print("ERROR:", error_count)
print("WARNING:", warning_count)
print("Report saved in report.txt")
print("Audit saved in audit.txt")
