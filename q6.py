logs = ["INFO", "ERROR", "WARNING", "INFO", "ERROR", "INFO", "WARNING", "ERROR", "ERROR"]

log_counts = {}

for log in logs:
    if log in log_counts:
        log_counts[log] += 1
    else:
        log_counts[log] = 1

print("Log frequencies:", log_counts)

unique_logs = list(log_counts.keys())
print("Unique log types:", unique_logs)

most_frequent = max(log_counts, key=log_counts.get)
print(f"Most frequent log type: {most_frequent} (appeared {log_counts[most_frequent]} times)")