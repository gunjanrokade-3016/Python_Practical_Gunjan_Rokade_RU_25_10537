# Question: 4.1 - Multi-File Log Analyzer & Report Generator
# Gunjan_Rokade_10537
 
import random
from datetime import datetime, timedelta
from collections import Counter
 
# ---- 1. Generate sample server.log (write mode) ----
levels = ["INFO", "WARNING", "ERROR"]
messages = {
    "INFO": ["User login successful", "Server started", "Request processed", "Backup completed"],
    "WARNING": ["Disk usage high", "Slow response detected", "Memory usage high"],
    "ERROR": ["Database connection failed", "Request timeout", "File not found"],
}
start = datetime(2026, 1, 15, 9, 0, 0)
with open("server.log", "w") as f:
    for i in range(25):
        lvl = random.choice(levels)
        ts = (start + timedelta(minutes=7 * i)).strftime("%Y-%m-%d %H:%M:%S")
        f.write(f"{ts} {lvl} {random.choice(messages[lvl])}\n")
 
# ---- 2. Analyse the log (read mode) ----
lines = words = chars = 0
severity = Counter()
word_counter = Counter()
with open("server.log", "r") as f:
    for line in f:
        lines += 1
        chars += len(line)
        parts = line.split()
        words += len(parts)
        severity[parts[2]] += 1
        word_counter.update(w.lower() for w in parts[3:])    # message words only
 
top5 = word_counter.most_common(5)
 
# ---- 3. Write report.txt ----
with open("report.txt", "w") as r:
    r.write("========== SERVER LOG REPORT ==========\n")
    r.write(f"Total lines      : {lines}\n")
    r.write(f"Total words      : {words}\n")
    r.write(f"Total characters : {chars}\n\n")
    r.write("Severity counts:\n")
    for lvl in levels:
        r.write(f"  {lvl:<8}: {severity[lvl]}\n")
    r.write("\nTop 5 frequent words:\n")
    for w, c in top5:
        r.write(f"  {w:<12}: {c}\n")
 
# ---- 4. Append execution timestamp to audit.txt (append mode) ----
with open("audit.txt", "a") as a:
    a.write(f"Report generated at {datetime.now():%Y-%m-%d %H:%M:%S}\n")
 
with open("report.txt") as r:
    print(r.read())
print("audit.txt updated.")

