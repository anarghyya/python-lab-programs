"""
Regular Expressions - core concepts (re module)
Run: python regex_basics.py
"""
import re

# re.search - first match only (returns a Match object or None)
text = "The order number is 4VV24CI001 and the total is 250"
m = re.search(r'\d+', text)
print("search:", m.group() if m else None)

# re.findall - all non-overlapping matches as a list of strings
print("findall:", re.findall(r'\d+', text))

# re.match - checks only at the start of the string
print("match on 'abc123':", re.match(r'[a-z]+', 'abc123'))
print("match on '123abc':", re.match(r'[a-z]+', '123abc'))

# \b word boundary - whole words only
print("without \\b:", re.findall(r'[a-zA-Z]+', '78ab'))
print("with \\b   :", re.findall(r'\b[a-zA-Z]+\b', '78ab'))

# re.compile with re.VERBOSE - multi-line pattern with comments
pattern = re.compile(r"""
    \b[a-zA-Z]        # must start with an alphabet
    [a-zA-Z0-9_]*     # then letters, digits or underscore
    \b                # whole word only
""", re.VERBOSE)
print("VERBOSE:", pattern.findall('ab98, ab_89, 78ab, ab#87'))

# A literal dot must be escaped (\.), otherwise it matches any character
print("escaped dot:", re.findall(r'\w+@vvce\.ac\.in', 'abc@vvce.ac.in abc@vvceXacXin'))

# Case-insensitive search
print("IGNORECASE:", re.findall(r'hello', 'Hello HELLO hello', re.IGNORECASE))
