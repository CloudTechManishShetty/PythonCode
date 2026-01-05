import os

FILE_NAME = "manish.txt"

def safeguard_file_operation():
    print("Safeguarding the file...")
    try:
        with open(FILE_NAME, 'r') as file:
            content = file.read().strip()
            print(content[:100]+("..." if len(content) > 100 else ""))
    except FileNotFoundError:
        print("File is Empty!")
        
        try:
            with open(FILE_NAME, 'w') as file:
                file.write("Students Records..")
        except IOError as e:
            print("Error creating File",e)

    except Exception as e:
        print("Something went Wrong!",e)
safeguard_file_operation()

safeguard_file_operation()