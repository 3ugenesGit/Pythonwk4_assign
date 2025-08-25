def read_write():
    #Ask user to input the filename
    filename = input("Enter the filename to read:")

    try:
        #Try opening and reading the file 
        with open(filename, "r") as file:
            content = file.read()


        #Modify the file content
        modified_content = content.upper()


        #Write modified content to a new file
        new_filename = "modified_" + filename
        with open (new_filename, "w") as new_file:
            new_file.write(modified_content)

        print(f"File read successfully! Modified content written to '{new_filename}'.")

    except FileNotFoundError:
        print("Error: The file was not found. Please check the filename.")

read_write()





read_write()