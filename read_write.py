"""
File: read_write.py
Author: Elvis
Description:
    This program demonstrates file reading and writing in Python.
    It reads content from an input file, modifies the content,
    and writes the modified version into a new output file.
"""

# Step 1: Read from an existing file
with open("input.txt", "r") as infile:
    content = infile.read()

# Step 2: Modify the content (for example: convert to uppercase)
modified_content = content.upper()

# Step 3: Write the modified content to a new file
with open("output.txt", "w") as outfile:
    outfile.write(modified_content)

print("File has been read successfully and a modified version written to output.txt")
