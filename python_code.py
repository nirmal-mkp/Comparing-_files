# import difflib

# with open(r"C:\Users\Tec Data\Desktop\nirmal\personal_projects\comparing filess\file -one.txt") as f1, open(r"C:\Users\Tec Data\Desktop\nirmal\personal_projects\comparing filess\file -two.txt") as f2:
#     diff = difflib.unified_diff(
#         f1.readlines(),
#         f2.readlines(),
#         fromfile=r"C:\Users\Tec Data\Desktop\nirmal\personal_projects\comparing filess\file -one.txt",
#         tofile=r"C:\Users\Tec Data\Desktop\nirmal\personal_projects\comparing filess\file -two.txt",
#     )
#     for line in diff:
#         print(line, end="")

# Compare-Object (Get-Content file1.py) (Get-Content file2.py)

import difflib

file1_path = r"C:\Users\Tec Data\Desktop\nirmal\personal_projects\comparing filess\file -one.txt"
file2_path = r"C:\Users\Tec Data\Desktop\nirmal\personal_projects\comparing filess\file -two.txt"

with open(file1_path, 'r', encoding='utf-8') as f1, open(file2_path, 'r', encoding='utf-8') as f2:
    file1_lines = f1.readlines()
    file2_lines = f2.readlines()

diff = difflib.unified_diff(
    file1_lines,
    file2_lines,
    fromfile=file1_path,
    tofile=file2_path,
    lineterm=''
)

for line in diff:
    print(line)
