# Name: Archana Choure
# Roll No: RU-25-10267
# Unit: 4
# Question: 4.1

import os
import re
import random
from collections import Counter
from datetime import datetime, timedelta

# Files hamesha isi script wale folder (Unit_4) mein banengi
BASE = os.path.dirname(os.path.abspath(__file__))
LOG_FILE = os.path.join(BASE, "server.log")
REPORT_FILE = os.path.join(BASE, "report.txt")
AUDIT_FILE = os.path.join(BASE, "audit.txt")


# ---------- STEP 1: SAMPLE LOG FILE BANANA (write mode "w") ----------
def create_log_file():
    levels = ["INFO", "WARNING", "ERROR"]
    messages = {
        "INFO": ["User login successful", "Server started on port 8080",
                 "Request processed successfully", "Backup completed successfully",
                 "Cache cleared successfully"],
        "WARNING": ["Disk usage is high", "Response time is slow",
                    "Memory usage above threshold", "Login attempt failed"],
        "ERROR": ["Database connection failed", "File not found",
                  "Server request timeout error", "Payment gateway failed"],
    }
    start = datetime(2026, 12, 19, 9, 0, 0)
    with open(LOG_FILE, "w") as f:
        for i in range(25):                                  # 25 lines (>= 20)
            time = start + timedelta(minutes=5 * i)
            level = random.choice(levels)
            msg = random.choice(messages[level])
            f.write(f"{time.strftime('%Y-%m-%d %H:%M:%S')} {level} {msg}\n")
    print(f"Log file created: {LOG_FILE}")


# ---------- STEP 2: LOG FILE PARSE KARNA (read mode "r") ----------
def analyze_log():
    total_lines = total_words = total_chars = 0
    severity = {"INFO": 0, "WARNING": 0, "ERROR": 0}
    all_words = []

    with open(LOG_FILE, "r") as f:
        for line in f:
            total_lines += 1
            total_chars += len(line)
            words = line.split()
            total_words += len(words)

            # severity count
            for level in severity:
                if level in words:
                    severity[level] += 1

            # frequent words ke liye sirf message part (timestamp aur level hata ke)
            message_words = words[3:]
            for w in message_words:
                all_words.append(re.sub(r"[^a-z]", "", w.lower()))

    all_words = [w for w in all_words if w]                  # khaali strings hatao
    top5 = Counter(all_words).most_common(5)
    return total_lines, total_words, total_chars, severity, top5


# ---------- STEP 3: REPORT LIKHNA (write mode "w") ----------
def write_report(lines, words, chars, severity, top5):
    with open(REPORT_FILE, "w") as f:
        f.write("=" * 40 + "\n")
        f.write("        SERVER LOG ANALYSIS REPORT\n")
        f.write("=" * 40 + "\n")
        f.write(f"Total lines      : {lines}\n")
        f.write(f"Total words      : {words}\n")
        f.write(f"Total characters : {chars}\n\n")
        f.write("Severity counts:\n")
        for level, count in severity.items():
            f.write(f"  {level:<8}: {count}\n")
        f.write("\nTop 5 most frequent words:\n")
        for rank, (word, count) in enumerate(top5, start=1):
            f.write(f"  {rank}. {word:<12} -> {count} times\n")
        f.write("=" * 40 + "\n")
    print(f"Report written: {REPORT_FILE}")


# ---------- STEP 4: AUDIT LOG (append mode "a") ----------
def write_audit():
    with open(AUDIT_FILE, "a") as f:
        f.write(f"Log analysis executed at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    print(f"Audit entry appended: {AUDIT_FILE}")


# ---------- MAIN ----------
levels = ["INFO", "WARNING", "ERROR"]
create_log_file()
lines, words, chars, severity, top5 = analyze_log()

print("\n--- Analysis Result ---")
print(f"Lines: {lines} | Words: {words} | Characters: {chars}")
print("Severity:", severity)
print("Top 5 words:", top5)

write_report(lines, words, chars, severity, top5)
write_audit()

# report ko screen par bhi dikhao
print("\n--- Contents of report.txt ---")
with open(REPORT_FILE, "r") as f:
    print(f.read())