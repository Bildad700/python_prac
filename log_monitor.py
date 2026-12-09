from pathlib import Path

file_path = Path(r"C:\Users\Admin\Documents\python_training\server.log")

with open(file_path, "r") as file:
    content = file.readlines()
    for line in content:
        print(content)

log_counts = {
    "INFO": 0,
    "WARNING": 0,
    "ERROR": 0
}

for line in content:
    if "INFO" in line:
        log_counts["INFO"]+= 1
    elif "WARNING" in line:
        log_counts["WARNING"]+= 1
    elif "ERROR" in line:
        log_counts["ERROR"]+= 1
print("Log Summary", log_counts)


errors = []
for line in content:
    if "ERROR" in line:
        errors.append(line)

print("ERROR REPORT")
print("-" * 32)

for error in errors:
    print(error.strip())