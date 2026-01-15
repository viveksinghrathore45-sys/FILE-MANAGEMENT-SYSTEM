# File Management App

import os

def create_file(filename):
    try:
        with open(filename,'x') as f:
           print(f"File created {filename} successfully")
    except FileExistsError:
        print(f"File Name {filename} already exists")
    except Exception as e:
        print("An error  occured")

def view_all_files():
    files = os.listdir()
    if not files:
        print("No files found")

    else:
        print("Files in directory")
        for file in files:
            print(files)

def deleate_file(filename):
    try:
        os.remove(filename)
        print(f"{filename} has been deleted succesfully")
    except FileExistsError:
        print("File not found")
    except Exception as e:
        print("An error  occured")

def read_file(filename):
    try:
        with open('sample.txt','r') as f:
            content = f.read()
            print(f"Content od {filename} :\n{content} ")
    except FileNotFoundError:
        print("File not found")
    except Exception as e:
        print("An error  occured")

def edit_file(filename):
    try:
        with open('sample.txt','a') as f:
            content = input("Enter Data to add = ")
            f.write(content + "\n")
            print(f"Content added  to {filename} successfully")
    except FileNotFoundError:
        print("File not found")
    except Exception as e:
        print("An error  occured")

def main():
    while True:
        print("File Management App")
        print("1. Create a new file")
        print("2. View all files")
        print("3. Delete a file")
        print("4. Read a file")
        print("5. Edit a file")
        print("6. Exit")
        choice = input("Enter your choice: ")
        if choice == "1":
            filename = input("Enter file name: ")
            create_file(filename)
        elif choice == "2":
           view_all_files()
        elif choice=="3":
            filename = input("Enter file name:")
            deleate_file(filename)
        elif choice == "4":
            filename = input("Enter file name:")
            read_file(filename)
        elif choice =="5":
            filename = input("Enter file name:")
            edit_file(filename)
        elif choice == "6":
            print("Closing The App")
            break
        else:
            print("Invalid Choice")
if __name__ == "__main__":
    main()






