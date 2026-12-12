"""Entry for 'The 3-Ingredient Home Recipe That Tastes Expensive'.

One line, at most 160 characters; the line below is 142 characters.
Writes the line plus a trailing newline to $OUTPUT_PATH, or to
/output/entry.txt when OUTPUT_PATH is not set.
"""

import os

LINE = "Eggs, butter, chives: whisk, cook low and slow in browned butter, pull while still glossy, shower with chives — hotel-brunch eggs for pennies."

assert len(LINE) <= 160, f"line is {len(LINE)} characters, over the 160 limit"

output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
with open(output_path, "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
