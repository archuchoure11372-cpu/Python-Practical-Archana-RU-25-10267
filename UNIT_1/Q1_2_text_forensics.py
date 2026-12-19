# Name: Archana Choure
# Roll No: RU-25-10267
# Unit: 1
# Question: 1.2

import re

# ---------- INPUT ----------
paragraph = input("Enter a multi-word paragraph: ")
password = input("Enter a candidate password: ")

# ---------- WORD & SENTENCE COUNT ----------
words = paragraph.split()
word_count = len(words)
sentence_count = len([s for s in re.split(r"[.!?]+", paragraph) if s.strip()])

# ---------- CHARACTER BREAKDOWN ----------
upper = lower = digits = spaces = special = 0
for ch in paragraph:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1
    elif ch.isdigit():
        digits += 1
    elif ch.isspace():
        spaces += 1
    else:
        special += 1

# ---------- PALINDROME & REVERSED WORDS ----------
clean_words = [w.strip(".,!?;:\"'").lower() for w in words]
palindromes = [w for w in clean_words if len(w) > 1 and w == w[::-1]]
reversed_words = [w[::-1] for w in clean_words]

# ---------- MASKED PREVIEW ----------
def mask_email(email):
    name, domain = email.split("@", 1)
    return name[0] + "*" * (len(name) - 1) + "@" + domain

def mask_phone(phone):
    return "*" * (len(phone) - 4) + phone[-4:]

masked_words = []
for w in words:
    token = w.strip(".,!?;:")
    if "@" in token and "." in token:
        masked_words.append(mask_email(token))
    elif token.isdigit() and len(token) >= 8:
        masked_words.append(mask_phone(token))
    else:
        masked_words.append(w)
masked_preview = " ".join(masked_words)

# ---------- PASSWORD STRENGTH ----------
score = 0
rules = []

if len(password) >= 10:
    score += 1
    rules.append("Length >= 10: PASS")
else:
    rules.append("Length >= 10: FAIL")

if any(c.isupper() for c in password) and any(c.islower() for c in password):
    score += 1
    rules.append("Mixed case: PASS")
else:
    rules.append("Mixed case: FAIL")

if any(c.isdigit() for c in password):
    score += 1
    rules.append("Contains digit: PASS")
else:
    rules.append("Contains digit: FAIL")

if any(not c.isalnum() and not c.isspace() for c in password):
    score += 1
    rules.append("Contains symbol: PASS")
else:
    rules.append("Contains symbol: FAIL")

if " " not in password:
    score += 1
    rules.append("No spaces: PASS")
else:
    rules.append("No spaces: FAIL")

if score <= 2:
    level = "Weak"
elif score <= 4:
    level = "Medium"
else:
    level = "Strong"

# ---------- REPORT ----------
print("\n" + "=" * 45)
print("          TEXT FORENSICS REPORT")
print("=" * 45)
print(f"Word count       : {word_count}")
print(f"Sentence count   : {sentence_count}")
print("\n--- Character Breakdown ---")
print(f"Uppercase        : {upper}")
print(f"Lowercase        : {lower}")
print(f"Digits           : {digits}")
print(f"Special symbols  : {special}")
print(f"Spaces           : {spaces}")
print(f"\nPalindrome words : {palindromes if palindromes else 'None'}")
print(f"Reversed words   : {' '.join(reversed_words)}")
print(f"Masked preview   : {masked_preview}")

print("\n" + "=" * 45)
print("         PASSWORD POLICY AUDIT")
print("=" * 45)
for r in rules:
    print(r)
print(f"\nStrength score   : {score}/5 ({level})")