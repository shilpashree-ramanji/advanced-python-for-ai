# Step 1: Create a document
with open("ai_document.txt", "w") as file:
    file.write("Python is powerful for AI Engineering.\n")
    file.write("Context managers help manage resources.")

print("Document created successfully.")


# Step 2: Read the document
with open("ai_document.txt", "r") as file:
    content = file.read()
    print("\nDocument content:")
    print(content)

# Step 3: Check whether the file is closed
print("\nIs file closed?", file.closed)


# Step 4: Read line by line
with open("ai_document.txt", "r") as file:
    for line in file:
        print("Processing:", line.strip())