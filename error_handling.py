"""
File: error_handling.py
Author: Elvis
Description:
    This program demonstrates error handling when working with files.
    It asks the user for a filename, tries to open and read it,
    and gracefully handles errors if the file cannot be read.
"""

try:
    # Ask user for filename
    filename = input("Enter the filename to open: ")

    # Try opening and reading the file
    with open(filename, "r") as f:
        content = f.read()
        print("\nFile content:\n")
        print(content)

# Handle case where file does not exist
except FileNotFoundError:
    print("Error: The file does not exist.")

# Handle case where user does not have permission
except PermissionError:
    print("Error: You do not have permission to read this file.")

# Handle any other unexpected error
except Exception as e:
    print("An unexpected error occurred:", e)

# This will always run, whether an error occurred or not
finally:
    print("\nProgram execution finished.")
