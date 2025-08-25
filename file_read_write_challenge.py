import os

# Use the folder where this script is located
script_folder = os.path.dirname(os.path.abspath(__file__))
input_file = os.path.join(script_folder, "input.txt")
output_file = os.path.join(script_folder, "output.txt")

# Step 1: Create input.txt
with open(input_file, "w") as infile:
    infile.write("Hello, this is my input file.\nPython will read this and modify it.")
print("'input.txt' created at:", input_file)

# Step 2: Read it
with open(input_file, "r") as infile:
    content = infile.read()

# Step 3: Modify it (uppercase)
modified_content = content.upper()

# Step 4: Write to output.txt
with open(output_file, "w") as outfile:
    outfile.write(modified_content)
print("'output.txt' created at:", output_file)






