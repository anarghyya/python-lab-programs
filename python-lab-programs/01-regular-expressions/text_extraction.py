"""
Regular Expressions - text extraction problems (Q1, Q5, Q7, Q9)
"""
import re


def q1_identifiers_and_numbers():
    """Q1: Extract valid identifiers (start with alphabet; letters, digits, underscore) and numbers."""
    text = input("Enter the text : ")
    identifiers = re.findall(r'\b[a-zA-Z][a-zA-Z0-9_]*\b', text)
    numbers = re.findall(r'\b\d+\b', text)
    print("The valid identifiers are")
    for i in identifiers:
        print(i)
    print("The numbers are :")
    for n in numbers:
        print(n)


def q5_hash_at_words_and_small_numbers():
    """Q5: Extract words starting with # and ending with @; extract numbers less than 100."""
    text = input("Enter the text : ")
    words = re.findall(r'#\w+@', text)
    numbers = re.findall(r'\b\d+\b', text)
    print("Extracted words are:")
    for w in words:
        print(w)
    print("Extracted numbers are:")
    for n in numbers:
        if int(n) < 100:
            print(n)


def q7_words_4_to_9_and_big_numbers():
    """Q7: Extract words with 4 to 9 characters; extract numbers greater than 99."""
    text = input("Enter the text : ")
    words = re.findall(r'\b[a-zA-Z]{4,9}\b', text)
    numbers = re.findall(r'\b\d+\b', text)
    print("Extracted words are:")
    for w in words:
        print(w)
    print("Extracted numbers are:")
    for n in numbers:
        if int(n) > 99:
            print(n)


def q9_vowel_words_and_even_odd_numbers():
    """Q9: Extract words ending with a vowel; even 3-digit numbers; odd 2-digit numbers."""
    text = input("Enter the text : ")
    words = re.findall(r'\b[a-zA-Z]*[aeiouAEIOU]\b', text)
    numbers = re.findall(r'\b\d+\b', text)
    print("Extracted words are:")
    for w in words:
        print(w)
    print("Extracted even numbers are:")
    for n in numbers:
        if len(n) == 3 and int(n) % 2 == 0:
            print(n)
    print("Extracted odd numbers are:")
    for n in numbers:
        if len(n) == 2 and int(n) % 2 != 0:
            print(n)


if __name__ == "__main__":
    q1_identifiers_and_numbers()
    q5_hash_at_words_and_small_numbers()
    q7_words_4_to_9_and_big_numbers()
    q9_vowel_words_and_even_odd_numbers()
