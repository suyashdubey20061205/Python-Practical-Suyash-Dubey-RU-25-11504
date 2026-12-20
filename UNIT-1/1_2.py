
text = input("Enter a paragraph: ")
password = input("Enter candidate password: ")

# Word and sentence count
words = text.split()
sentences = text.count('.') + text.count('!') + text.count('?')

print("\n----- TEXT FORENSICS REPORT -----")
print("Word Count:", len(words))
print("Sentence Count:", sentences)

# Character breakdown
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

print("\nCharacter Breakdown:")
print("Uppercase:", upper)
print("Lowercase:", lower)
print("Digits:", digits)
print("Special Symbols:", special)
print("Spaces:", spaces)

# Palindrome words
palindromes = []
for word in words:
    clean = word.strip(".,!?;:").lower()
    if len(clean) > 1 and clean == clean[::-1]:
        palindromes.append(clean)

print("\nPalindrome Words:", palindromes)

# Reverse each word
reversed_words = [word[::-1] for word in words]
print("Reversed Words:", reversed_words)

# Masked preview
masked = text
if "@" in text:
    parts = text.split()
    for word in parts:
        if "@" in word:
            email = word.strip(".,!?")
            if "@" in email:
                name, domain = email.split("@", 1)
                if len(name) > 1:
                    hidden = name[0] + "*" * (len(name) - 1)
                    masked = masked.replace(
                        email, hidden + "@" + domain
                    )

print("Masked Preview:", masked)

# Password security audit
score = 0

print("\n----- PASSWORD AUDIT -----")

rules = [
    (len(password) >= 10, "Length at least 10"),
    (any(c.islower() for c in password) and
     any(c.isupper() for c in password), "Mixed case"),
    (any(c.isdigit() for c in password), "Contains digit"),
    (any(not c.isalnum() and not c.isspace()
         for c in password), "Contains symbol"),
    (not any(c.isspace() for c in password), "No spaces")
]

for passed, rule in rules:
    if passed:
        score += 1
        print(rule + ": PASS")
    else:
        print(rule + ": FAIL")

print("Password Strength:", score, "/ 5")

if score == 5:
    print("Strong Password")
elif score >= 3:
    print("Moderate Password")
else:
    print("Weak Password")
