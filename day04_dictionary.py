# 1. Print the employee's name.
# 2. Update the role to AI Engineer.
# 3. Add a new key location with value Dubai.
# 4. Retrieve the missing salary key safely, with default value Not available.
employee = {
    "name":"Sarah",
    "role":"Python developer",
    "department" : "Engineering",
    "experience":5
}

print(f"Employee name: {employee['name']}")
print(employee['role'])
employee["role"] = "AI Engineer"
employee["location"] = "Dubai"
salary = employee.get("salary", "Not available")
print(f"Employee salary: {salary}") 
print(employee['role'])


levels = ["INFO", "ERROR", "INFO", "WARNING", "ERROR", "ERROR"]

frequency = {}

for i in range(0, len(levels)):
    frequency[levels[i]] = frequency.get(levels[i], 0) + 1
    # if frequency.get(levels[i], 0) > 0:
    #     frequency[levels[i]] = frequency[levels[i]] + 1
    # else:
    #     frequency[levels[i]] = 1

print(frequency)


log_summary = {}

for i in range(0, len(logs)):
    split_log = logs[i].split(":")
    level = split_log[0]
    log_summary[level] = log_summary.get(level, 0) + 1

print(log_summary)
