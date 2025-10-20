def caesar_cipher(text):
    result = ""
    for char in text:
        if char.isalpha():
            ascii_offset = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - ascii_offset + 3) % 26 + ascii_offset)
        else:
            result += char
    return result

message = input("Enter message to encrypt: ")
print("Encrypted:", caesar_cipher(message))
