# File input/output
filename = "sample.txt"
with open(filename, "w") as f:
    f.write("Hello from Python file I/O!")

with open(filename, "r") as f:
    print("File content:", f.read())
