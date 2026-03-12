#TODO: Create a letter using starting_letter.txt 
#for each name in invited_names.txt
#Replace the [name] placeholder with the actual name.
#Save the letters in the folder "ReadyToSend".
    
#Hint1: This method will help you: https://www.w3schools.com/python/ref_file_readlines.asp
    #Hint2: This method will also help you: https://www.w3schools.com/python/ref_string_replace.asp
        #Hint3: THis method will help you: https://www.w3schools.com/python/ref_string_strip.asp


invite_filepath = "./100 days of code - Public/day 24 - Files Directories & Paths/Mail Merge Project Start/Input/Names/invited_names.txt"
letter_path = "./100 days of code - Public/day 24 - Files Directories & Paths/Mail Merge Project Start/Input/Letters/starting_letter.txt"
save_path = "./100 days of code - Public/day 24 - Files Directories & Paths/Mail Merge Project Start/Mail Merge Project Start/Output/ReadyToSend/"

with open(invite_filepath, "r") as names_list: #Opens the invite_names.txt file and sets it to the names_list variable
    names = names_list.readlines() #Saves each name in a list

with open(letter_path) as letter_file: #Opens starting_letter.txt file and sets to variable letter_file
    letter_contents = letter_file.read()
    for name in names: #Iterating through the names in the names list
        stripped_name = name.strip() #Strips the spaces of the names
        new_letter = letter_contents.replace("[name]", stripped_name) #Replacing the [name] string with the correct name and saving to new_letter
        with open(save_path +f"letter_for_{stripped_name}.docx", "w") as completed_letter: #Basically sets the filepath to completed_letter
            completed_letter.write(new_letter)#Actually writing the contents of new_letter into the completed_letter file directory

