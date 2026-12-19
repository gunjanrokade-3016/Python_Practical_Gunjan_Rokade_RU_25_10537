# Question: 4.2 - Structured Data ETL Pipeline (CSV -> JSON, XML & HTML)
#Gunjan_Rokade_10537

import csv
import json
import xml.etree.ElementTree as ET
from collections import defaultdict
 
# ---- Create sample CSV ----
rows = [
    ("ID", "Name", "Branch", "Score", "Status"),
    (1, "Aman", "CSE", 82, "Pass"), (2, "Bhavna", "ECE", 74, "Pass"),
    (3, "Chirag", "CSE", 35, "Fail"), (4, "Divya", "ME", 91, "Pass"),
    (5, "Esha", "ECE", 66, "Pass"), (6, "Farhan", "ME", 48, "Pass"),
    (7, "Gita", "CSE", 58, "Pass"), (8, "Harsh", "CE", 29, "Fail"),
    (9, "Isha", "CE", 77, "Pass"), (10, "Jay", "CSE", 88, "Pass"),
    (11, "Kiran", "ECE", 52, "Pass"),
]
with open("students.csv", "w", newline="") as f:
    csv.writer(f).writerows(rows)
 
# ---- Read CSV ----
with open("students.csv", newline="") as f:
    records = list(csv.DictReader(f))
for r in records:
    r["ID"], r["Score"] = int(r["ID"]), float(r["Score"])
 
# ---- Summary statistics ----
scores = [r["Score"] for r in records]
print(f"Mean: {sum(scores)/len(scores):.2f}  Min: {min(scores)}  Max: {max(scores)}")
groups = defaultdict(list)
for r in records:
    groups[r["Branch"]].append(r["Score"])
for b, s in groups.items():
    print(f"  {b:<4} count={len(s)}  avg={sum(s)/len(s):.2f}")
 
# ---- Filter: score >= 50 ----
THRESHOLD = 50
filtered = [r for r in records if r["Score"] >= THRESHOLD]
print(f"{len(filtered)} records have Score >= {THRESHOLD}")
 
# ---- Export JSON ----
with open("students.json", "w") as f:
    json.dump(filtered, f, indent=4)
 
# ---- Export XML ----
root = ET.Element("Students")
for r in filtered:
    s = ET.SubElement(root, "Student", id=str(r["ID"]))
    for key in ("Name", "Branch", "Score", "Status"):
        ET.SubElement(s, key).text = str(r[key])
ET.indent(root)
ET.ElementTree(root).write("students.xml", encoding="utf-8", xml_declaration=True)
 
# ---- Export styled HTML ----
html = """<html><head><title>Student Report</title><style>
body{font-family:Arial;margin:30px}
table{border-collapse:collapse;width:70%}
th{background:#2c3e50;color:white;padding:8px}
td{border:1px solid #ccc;padding:8px;text-align:center}
tr:nth-child(even){background:#f2f2f2}
</style></head><body><h2>Student Performance Report</h2><table>
<tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>
"""
for r in filtered:
    html += (f"<tr><td>{r['ID']}</td><td>{r['Name']}</td><td>{r['Branch']}</td>"
             f"<td>{r['Score']}</td><td>{r['Status']}</td></tr>\n")
html += "</table></body></html>"
with open("students.html", "w") as f:
    f.write(html)
 
print("Created: students.json, students.xml, students.html")
