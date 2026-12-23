# TODO: Create a letter using starting_letter.txt

with open("./Input/Letters/starting_letter.txt", mode="r") as file:
    content = file.read()
    print(content)

    with open("./Input/Names/invited_names.txt", mode="r") as file:
        names = file.readlines()
        for name in names:
            clean_name = name.strip()  # Removes the trailing \n
            new_letter = content.replace("[name]", clean_name)
            with open(f"./Output/ReadyToSend/letter_for_{clean_name}.txt", mode="w") as output_file:
                output_file.write(new_letter)
            print(clean_name)


# for each name in invited_names.txt
# Replace the [name] placeholder with the actual name.
# Save the letters in the folder "ReadyToSend".

# Hint1: This method will help you: https://www.w3schools.com/python/ref_file_readlines.asp
# Hint2: This method will also help you: https://www.w3schools.com/python/ref_string_replace.asp
# Hint3: THis method will help you: https://www.w3schools.com/python/ref_string_strip.asp
