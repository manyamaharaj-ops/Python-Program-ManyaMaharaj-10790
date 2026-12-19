# Name: Adarsh Singh
# Roll No: 10069
# Unit: 1
# Question: 1.2

import re

# Accept paragraph
paragraph = input("Enter a paragraph: ")

# Accept password
password = input("Enter a password: ")

# Word and sentence count
words = paragraph.split()
word_count = len(words)
sentence_count = len(re.findall(r'[.!?]+', paragraph))

# Character breakdown
uppercase = 0
lowercase = 0
digits = 0
special = 0
spaces = 0

for ch in paragraph:
    if ch.isupper():
        uppercase += 1
    elif ch.islower():
        lowercase += 1
    elif ch.isdigit():
        digits += 1
    elif ch.isspace():
        spaces += 1
    else:
        special += 1

# Palindrome words
palindrome_words = []

for word in words:
    clean = re.sub(r'[^a-zA-Z0-9]', '', word).lower()

    if len(clean) > 1 and clean == clean[::-1]:
        palindrome_words.append(word)

# Reverse words
reversed_words = []

for word in words:
    reversed_words.append(word[::-1])

# Masked preview
print("\n===== TEXT FORENSICS REPORT =====")

print("Total Words:", word_count)
print("Total Sentences:", sentence_count)

print("Uppercase Letters:", uppercase)
print("Lowercase Letters:", lowercase)
print("Digits:", digits)
print("Special Symbols:", special)
print("Spaces:", spaces)

print("Palindrome Words:", palindrome_words)
print("Reversed Words:", reversed_words)

# Mask email or phone
if "@" in paragraph:
    parts = paragraph.split()

    for item in parts:
        if "@" in item:
            email = item.strip(".,!?")
            username, domain = email.split("@", 1)

            if username:
                masked = username[0] + "*" * max(0, len(username) - 1)
                print("Masked Email:", masked + "@" + domain)
                break

elif any(ch.isdigit() for ch in paragraph):
    for item in words:
        number = re.sub(r'\D', '', item)

        if len(number) >= 10:
            print("Masked Phone:", "*" * (len(number) - 4) + number[-4:])
            break
else:
    print("No Email or Phone Found")

# Password security rules
print("\n===== PASSWORD SECURITY CHECK =====")

score = 0

if len(password) >= 10:
    print("1. Length: Passed")
    score += 1
else:
    print("1. Length: Failed")

if any(ch.isupper() for ch in password) and any(ch.islower() for ch in password):
    print("2. Mixed Case: Passed")
    score += 1
else:
    print("2. Mixed Case: Failed")

if any(ch.isdigit() for ch in password):
    print("3. Digit: Passed")
    score += 1
else:
    print("3. Digit: Failed")

if any(not ch.isalnum() and not ch.isspace() for ch in password):
    print("4. Symbol: Passed")
    score += 1
else:
    print("4. Symbol: Failed")

if " " not in password:
    print("5. No Spaces: Passed")
    score += 1
else:
    print("5. No Spaces: Failed")

print("\nPassword Strength:", score, "/ 5")

if score == 5:
    print("Strong Password")
elif score >= 3:
    print("Medium Password")
else:
    print("Weak Password")