import re

# Exercise 1
txt1 = "Python was created in 1991, Python 3 came out in 2008, and this lab was written in 2026."
years = re.findall(r"\b\d{4}\b", txt1)
print(years)

# Exercise 2
txt2 = "Hanoi and Saigon are two big cities in Vietnam"
cap_words = re.findall(r"\b[A-Z][a-z]+\b", txt2)
print(cap_words)

# Exercise 3
txt3 = "Learning #Python with #regex is fun! #100DaysOfCode # done"
hashtags = re.findall(r"#\w+", txt3)
print(hashtags)

# Exercise 4
codes = ["ABC-123", "XYZ-999", "abc-123", "AB-1234", "ABCD-123", "ABC123"]
code_pattern = r"[A-Z]{3}-\d{3}"
for code in codes:
    status = "Valid" if re.fullmatch(code_pattern, code) else "Invalid"
    print(f"{code} {status}")

# Exercise 5
phones = ["0912345678", "0387654321", "0123456789", "091234567", "09123456789", "0912 345 678"]
phone_pattern = r"0[35789]\d{8}"
for phone in phones:
    status = "Valid" if re.fullmatch(phone_pattern, phone) else "Invalid"
    print(f"{phone} {status}")

# Exercise 6
txt6 = "Hello!!! How are you??? I'm fine, thanks."
cleaned_text = re.sub(r"[^\w\s]", "", txt6)
print(cleaned_text)

# Exercise 7
txt7 = "apple, banana; orange|grape  mango"
fruits = re.split(r"[,;|\s]+", txt7)
print(fruits)

# Q1: re.match() checks for a match starting only at the beginning of the string, 
# even if extra characters follow. re.fullmatch() requires the entire string from start to end to match the pattern. 
# For example, with pattern r"\d+" on "123abc", re.match() matches "123" while re.fullmatch() returns None.

# Q2: Raw strings prevent Python from interpreting backslashes as escape sequences before the regex engine sees them. 
# This avoids unwanted bugs and keeps patterns like r"\d+" clear

# Q3: \d matches any ASCII digit (0-9), \w matches word characters (letters, digits, and underscores), 
# \s matches whitespace characters (spaces, tabs, newlines), and \b 
# matches a zero-width word boundary between a word and a non-word character.

# Q4: The + quantifier matches one or more repetitions of the preceding token (at least 1), 
# whereas * matches zero or more repetitions (0 or more). 
# For example, r"ab+" matches "ab" and "abb" but not "a", while r"ab*" matches "a", "ab", and "abb" etc.