import re

# 1. Extract +91 phone numbers.
text="Call +91-9876543210 or +91-9123456780."
print(re.findall(r"\+91-\d{10}",text))

# 2. Find first DD/MM/YYYY date.
notice="Event is on 18/02/2027. Apply before 25/02/2027."
found=re.search(r"\b\d{2}/\d{2}/\d{4}\b",notice)
print(found.group() if found else "No date found")

# 3. Replace whole and decimal numbers with NUM.
review="Shoes cost 1299.50 and got 4 stars in 2 days."
print(re.sub(r"\b\d+(?:\.\d+)?\b","NUM",review))

# 4. Return usernames from email addresses.
def extract_usernames(text):
    return re.findall(r"\b([A-Za-z0-9._%+-]+)@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",text)
print(extract_usernames("dev_team@example.com and help@college.in"))

# 5. Match Indian and US phone formats.
contacts="India +91-9876543210; US (415) 555-2671."
pattern=r"(?:\+91-\d{10}|\(\d{3}\) \d{3}-\d{4})"
print(re.findall(pattern,contacts))
