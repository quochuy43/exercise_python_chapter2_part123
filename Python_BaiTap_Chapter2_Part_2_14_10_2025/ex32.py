def caesar(text, shift, decrypt=False):
    if decrypt:
        shift = -shift
    result = ""
    for char in text:
        if char.isalpha():
            ascii_offset = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - ascii_offset + shift) % 26 + ascii_offset)
        else:
            result += char
    return result

text = input("Enter text: ")
shift = int(input("Enter shift amount: "))
mode = input("Encrypt/Decrypt (E/D)? ").upper()
print(caesar(text, shift, mode == 'D'))
