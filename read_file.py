file = open('input.txt', 'r')
content = file.read()
print(content.count(""))
print(content.upper())

file2 = open('output.txt', 'w')
file2.write(str(content.count("")))
file2.write(content.upper())
print("\n\nSuccessfully written to the file")