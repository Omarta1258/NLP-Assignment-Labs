# Lab 1: Regex Date Extraction
import re

text = """
Here are some dates: 15-03-2024, 07/25/2023, 31-12-1999, 01/01/2000,
invalid date: 32-13-2020, 25-05-2026, 12/31/2025, and 00-00-0000.
My birthday is 09-08-2001 and the meeting is on 11/15/2024.
"""

# Regex to match DD-MM-YYYY and MM/DD/YYYY formats
pattern = r'\b(?:\d{2}-\d{2}-\d{4}|\d{2}/\d{2}/\d{4})\b'

dates_found = re.findall(pattern, text)

print("Original Text:")
print(text)
print("\nDates Found:")
for d in dates_found:
    print(f"  - {d}")
print(f"\nTotal dates extracted: {len(dates_found)}")
