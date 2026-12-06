"""
Regular Expressions - Q3: extract VVCE and Gmail IDs separately.
"""
import re

text = input("Enter the text : ")
vvce_ids = re.findall(r'[a-zA-Z0-9._]+@vvce\.ac\.in', text)
gmail_ids = re.findall(r'[a-zA-Z0-9._]+@gmail\.com', text)

print("VVCE mail IDs are :")
for i in vvce_ids:
    print(i)
print("Gmail IDs are :")
for i in gmail_ids:
    print(i)
