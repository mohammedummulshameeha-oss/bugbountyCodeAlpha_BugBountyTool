import re

print("🔍 Basic Bug Bounty Tool")
print("------------------------")

# Sample vulnerable code (you can also scan files later)
code = input("Paste your code here:\n")

# 1. Detect hardcoded passwords
if re.search(r'password\s*=\s*["\'].*["\']', code):
    print("⚠️ Hardcoded password detected!")

# 2. Detect SQL Injection patterns
if re.search(r'SELECT .* FROM .* WHERE .*["\'] \+ .*', code):
    print("⚠️ Possible SQL Injection vulnerability!")

# 3. Detect weak passwords
weak_passwords = ["123456", "password", "admin", "admin123"]

for pwd in weak_passwords:
    if pwd in code:
        print(f"⚠️ Weak password found: {pwd}")

# 4. Detect missing input validation
if "input(" in code and "strip()" not in code:
    print("⚠️ Input validation missing!")

print("✅ Scan Completed!")
