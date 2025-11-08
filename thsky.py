'''# palindrome.py
# Simple palindrome checker (works for single words or phrases ignoring spaces/punctuation and case)

import re

def is_palindrome(s: str) -> bool:
    # remove non-alphanumeric characters and convert to lowercase
    cleaned = re.sub(r'[^A-Za-z0-9]', '', s).lower()
    return cleaned == cleaned[::-1]

if __name__ == "__main__":
    text = input("Enter text to check for palindrome: ")
    if is_palindrome(text):
        print("Yes — it's a palindrome.")
    else:
        print("No — not a palindrome.")'''





if __name__ == "__main__":
    text = input("Enter text to check for palindrome: ")
    import re
    cleaned = re.sub(r'[^A-Za-z0-9]', '', text).lower()
    # NEW: show the cleaned input so user understands what is being checked
    print("Cleaned input (letters & digits only):", cleaned)
    if cleaned == cleaned[::-1]:
        print("Yes — it's a palindrome.")
    else:
        print("No — not a palindrome.")
