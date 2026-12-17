import sys
import re

if len(sys.argv) != 2:
    print("Invalid Input")
    sys.exit(1)

option = sys.argv[1]

if option == "read":
    filename = input("Enter file name: ")
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            print(f.read())
    except FileNotFoundError:
        print("File not found.")

elif option == "append":
    src_file = input("Enter source file name: ")
    dest_file = input("Enter destination file name: ")
    try:
        with open(src_file, 'r', encoding='utf-8') as src:
            data = src.read()
        with open(dest_file, 'a', encoding='utf-8') as dest:
            dest.write(data)
        print("Data appended successfully.")
    except FileNotFoundError:
        print("File not found.")

elif option == "find":
    filename = input("Enter file name: ")
    word = input("Enter word to search: ")
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            content = f.read()
        count = len(re.findall(rf'\b{re.escape(word)}\b', content))
        print(f"Occurrences of '{word}': {count}")
    except FileNotFoundError:
        print("File not found.")

else:
    print("Invalid Input")
