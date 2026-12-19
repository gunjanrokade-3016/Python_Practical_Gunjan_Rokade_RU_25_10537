# Question: 1.2 - Text Forensics & Password Policy Auditor
# Gunjan_Rokade_10537
 
import re
 
text = input("Enter a multi-word paragraph: ")
password = input("Enter a candidate password: ")
 
# ---------- Text report ----------
words = [w.strip(".,!?;:'\"()") for w in text.split()]
words = [w for w in words if w]
sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]
 
upper = lower = digits = special = spaces = 0
for ch in text:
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
 
palindromes = [w for w in words if len(w) > 1 and w.lower() == w.lower()[::-1]]
reversed_words = [w[::-1] for w in words]
 
print("\n========== TEXT FORENSICS REPORT ==========")
print("Word count      :", len(words))
print("Sentence count  :", len(sentences))
print("Uppercase       :", upper)
print("Lowercase       :", lower)
print("Digits          :", digits)
print("Special symbols :", special)
print("Spaces          :", spaces)
print("Palindrome words:", palindromes if palindromes else "None")
print("Reversed words  :", " ".join(reversed_words))
 
 
# ---------- Masked preview ----------
def mask_email(email):
    name, domain = email.split("@")
    return name[0] + "*" * (len(name) - 1) + "@" + domain
 
 
def mask_phone(phone):
    return "*" * (len(phone) - 4) + phone[-4:]
 
 
print("\n--- Masked Preview ---")
for token in text.split():
    token = token.strip(",;")
    if "@" in token and "." in token:
        print("Email :", token, "->", mask_email(token))
    elif token.isdigit() and len(token) >= 8:
        print("Phone :", token, "->", mask_phone(token))
 
# ---------- Password audit ----------
rules = {
    "Length >= 10": len(password) >= 10,
    "Has upper & lower case": any(c.isupper() for c in password) and any(c.islower() for c in password),
    "Has a digit": any(c.isdigit() for c in password),
    "Has a symbol": any(not c.isalnum() and not c.isspace() for c in password),
    "No spaces": " " not in password,
}
score = sum(rules.values())
 
print("\n========== PASSWORD AUDIT ==========")
for rule, passed in rules.items():
    print(f"{rule:<25}: {'PASS' if passed else 'FAIL'}")
labels = {5: "Very Strong", 4: "Strong", 3: "Medium", 2: "Weak", 1: "Very Weak", 0: "Very Weak"}
print(f"Strength score: {score}/5  ({labels[score]})")

