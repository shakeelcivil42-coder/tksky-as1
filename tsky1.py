# freq_count.py
# Count frequency of elements in a list (numbers or words). Input as comma-separated values.

from collections import Counter

def frequency_from_list(items):
    return Counter(items)

if __name__ == "__main__":
    raw = input("Enter items separated by commas (e.g. apple,banana,apple): ")
    # split, trim whitespace
    items = [i.strip() for i in raw.split(",") if i.strip() != ""]
    counts = frequency_from_list(items)
    print("Frequencies:")
    for item, count in counts.items():
        print(f"{item}: {count}")
