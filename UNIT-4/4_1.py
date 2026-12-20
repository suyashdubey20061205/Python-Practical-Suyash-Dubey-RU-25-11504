
# Unit 4 - Q4.1
# Multi-File Log Analyzer & Report Generator

from datetime import datetime
from collections import Counter

# Generate sample log file
logs = [
    "INFO Server started successfully",
    "INFO User logged in",
    "WARNING Low memory detected",
    "ERROR Database connection failed",
    "INFO Server running normally",
    "INFO User logged out",
    "WARNING Disk space is low",
    "ERROR File not found",
    "INFO Backup completed",
    "INFO User logged in",
    "WARNING High CPU usage",
    "ERROR Network connection lost",
    "INFO Server restarted",
    "INFO Backup started",
    "WARNING Memory usage high",
    "ERROR Access denied",
    "INFO User logged in",
    "INFO File uploaded",
    "WARNING Disk space is low",
    "ERROR Server failure"
]

# Write log file
with open("server.log", "w") as f:
    for log in logs:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        f.write(timestamp + " " + log + "\n")

# Read and analyze log file
with open("server.log", "r") as f:
    data = f.read()

lines = data.splitlines()

total_lines = len(lines)
total_words = len(data.split())
total_chars = len(data)

info = warning = error = 0

for line in lines:
    if "INFO" in line:
        info += 1
    elif "WARNING" in line:
        warning += 1
    elif "ERROR" in line:
        error += 1

# Find top 5 frequent words
words = data.lower().split()
clean_words = []

for word in words:
    clean_words.append(word.strip(".,:!?"))

top_words = Counter(clean_words).most_common(5)

# Generate report
report = f"""
===== SERVER LOG REPORT =====

Total Lines: {total_lines}
Total Words: {total_words}
Total Characters: {total_chars}

INFO Messages: {info}
WARNING Messages: {warning}
ERROR Messages: {error}

Top 5 Frequent Words:
"""

for word, count in top_words:
    report += f"{word}: {count}\n"

# Write report file
with open("report.txt", "w") as f:
    f.write(report)

# Append execution timestamp to audit file
with open("audit.txt", "a") as f:
    f.write("Executed at: " + str(datetime.now()) + "\n")

print(report)
print("Report saved in report.txt")
print("Audit timestamp saved in audit.txt")
