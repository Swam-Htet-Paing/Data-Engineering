import re
import numpy as np

raw_data = """
ID: 2274801001 | Name: Nguyen Van An | Email: an.nv@vlu.edu.vn | Phone: 0912345678 | Scores: Math=8.5, Python=9, English=7.5
ID: 2274801002 | Name: Tran Thi Binh | Email: binh.tt@gmail.com | Phone: 0387654321 | Scores: Math=6, Python=5.5, English=7
ID: 2274801003 | Name: Le Minh Chau | Email: chau.lm@@vlu.edu.vn | Phone: 0123456789 | Scores: Math=9.5, Python=10, English=8
ID: 1274801004 | Name: Pham Quoc Dung | Email: dung.pq@vlu.edu.vn | Phone: 0978123456 | Scores: Math=4, Python=3.5, English=5
ID: 2274801005 | Name: Hoang Gia Huy | Email: huy.hg@yahoo.com | Phone: 090123456 | Scores: Math=7, Python=8, English=6.5
ID: 2274801006 | Name: Vo Thanh Lan | Email: lan.vt@vlu.edu.vn | Phone: 0356789012 | Scores: Math=5, Python=4.5, English=6
"""

print("A1")
lines = []
for line in raw_data.strip().split("\n"):
  if line.strip():
    lines.append(line)
print(f"Number of records: {len(lines)}")

print("\nA2")
records = []
pattern = (r"ID:\s*(\d+)\s*\|\s*Name:\s*(.+?)\s*\|\s*Email:\s*(\S+)\s*\|"
           r"\s*Phone:\s*(\d+)\s*\|\s*Scores:\s*(.+)")
for line in lines:
  record = re.search(pattern, line).groups()
  records.append(record)
print(records[0])

print("\nA3")
id_ok = r"2\d{9}"
email_ok = r"[\w.]+@\w+(\.\w+)+"
phone_ok = r"0[35789]\d{8}"
valid_data = []

for id, name, email, phone, scores in records:
  problems = []
  if not re.fullmatch(id_ok, id):
    problems.append("Id")
  if not re.fullmatch(email_ok, email):
    problems.append("Email")
  if not re.fullmatch(phone_ok, phone):
    problems.append("Phone")
  valid_data.append(len(problems) == 0)
  if problems:
    print("Invalid: ", name, problems) 

valid_data = np.array(valid_data)
print("Valid students: ", valid_data.sum())

print("\nA4")
vlu = [r[2] for r, ok in zip(records, valid_data)
if ok and re.search(r"@vlu\.edu\.vn$", r[2])]
print(vlu)

print("\nA5")
scores = [re.findall(r"\d+(?:\.\d+)?", r[4]) for r in records]
subjects = re.findall(r"([A-Za-z]+)=", records[0][4])
print(scores[0], subjects)

print("\nA6")
masked = [re.sub(r"\d(?=\d{3})", "*", r[3]) for r in records]

print("\nB1")
S = np.array(scores, dtype=float)
names = np.array([r[1] for r in records])
print(S.shape, S.dtype)

print("\nB2")
avg = S.mean(axis=1)
print(np.round(avg, 2))

print("\nB3")
print("Average:", np.round(S.mean(axis=0), 2))
print("Max: ", S.max(axis=0))

print("\nB4")
i = avg.argmax()
print(f"Top student: {names[i]} ({avg[i]:.2f})")

print("\nB5")
print(names[avg >= 8]) 

print("\nB6")
print("Fails per subject:", (S < 5).sum(axis=0))
print("Students with a fail:", names[(S < 5).any(axis=1)])

print("\nB7")
norm = (S - S.min(axis=0)) / (S.max(axis=0) - S.min(axis=0))
print(np.round(norm[0], 2))

print("\nB8")
grade = np.where(avg >= 8, "A",
np.where(avg >= 6.5, "B",
np.where(avg >= 5, "C", "F")))
print(grade)

print("\nC1")
for i in np.where(valid_data)[0]:
  print(f"{names[i]:<16}{avg[i]:>5.2f} {grade[i]} {masked[i]}")

print("\nC2")
print(round(avg[valid_data].mean(), 2))
