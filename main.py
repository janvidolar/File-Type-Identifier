from reader import read_bytes
from checker import check_file

print("=" * 50)
print("   FILE TYPE IDENTIFICATION TOOL")
print("   Cybersecurity Project")
print("=" * 50)

file_path = input("\ngive me a file path: ")
#read a bite
header = read_bytes(file_path)

result = check_file(file_path, header)

print("\nResult:", result)
print("\nMagic Bytes:", header.hex().upper())