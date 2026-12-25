import os

output_dir = "/output"  # sandbox root
entry_file = os.path.join(output_dir, "entry.txt")

os.makedirs(output_dir, exist_ok=True)

with open(entry_file, "w", encoding="utf-8") as f:
    f.write("I ran a freshness check at 06:04. The last mince pie failed it. Disposal is my job. I am sorry about the crumbs. I am not sorry about the pie.")