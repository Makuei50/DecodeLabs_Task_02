def encrypt_char(char, shift):
    if char.isupper():
        return chr((ord(char) - 65 + shift) % 26 + 65)
    elif char.islower():
        return chr((ord(char) - 97 + shift) % 26 + 97)
    else:
        return char
    
def encrypt_text(text, shift):
    result = ""
    for char in text:
        result += encrypt_char(char, shift)
    return result 

def decrypt_text(text, shift):
    return encrypt_text(text, -shift) 

def main():
    print("DecodeLabs — Caesar Cipher Tool")
    print("Type 'quit' to exit.\n")

    while True:
        text = input("Enter text to encrypt: ")
        if text.lower() == "quit":
            print("Goodbye.")
            break

        shift_input = input("Enter shift key (a number): ")
        if not shift_input.lstrip("-").isdigit():
            print("Please enter a valid whole number.\n")
            continue
        shift = int(shift_input)

        encrypted = encrypt_text(text, shift)
        decrypted = decrypt_text(encrypted, shift)

        print(f"\nOriginal:   {text}")
        print(f"Encrypted:  {encrypted}")
        print(f"Decrypted:  {decrypted}\n")


if __name__ == "__main__":
    main()  