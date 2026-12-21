import os

# Create source file
fd = os.open("source.txt", os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
os.write(fd, b"Welcome to Operating Systems Lab!")
os.close(fd)

# Open source file for reading
source_fd = os.open("source.txt", os.O_RDONLY)

# Read file content
data = os.read(source_fd, 1024)
os.close(source_fd)

# Create destination file
dest_fd = os.open("destination.txt", os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)

# Write content into destination file
os.write(dest_fd, data)
os.close(dest_fd)

print("File copied successfully!")
print("Copied content:", data.decode())
