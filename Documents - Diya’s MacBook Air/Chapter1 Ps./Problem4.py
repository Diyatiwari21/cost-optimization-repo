# WAP to print the contents of a directory using the os module .Search online for a function that does that!

import os

# Get the directory path from the user
directory_path = input("Enter the directory path: ")

# Check if the path exists
if os.path.exists(directory_path):
    # List the contents of the directory
    contents = os.listdir(directory_path)
    print(f"Contents of '{directory_path}':")
    for item in contents:
        print(item)
else:
    print("Invalid directory path. Please enter a valid path.")

