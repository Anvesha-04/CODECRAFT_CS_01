def caesar_cipher(text, shift, mode):
    result = ""
    for ch in text:
        if ch.isalpha():
            base = ord('a') if ch.islower() else ord('A')
            shift_val = shift if mode == 'e' else -shift
            result += chr((ord(ch) - base + shift_val) % 26 + base)
        else:
            result += ch
    return result

def main():
    print("**** Caesar Cipher Tool ****")
    mode = input("Choose operation: 'e' to encrypt, 'd' to decrypt: ").lower()
    while mode not in ['e', 'd']:
        print("invalid input. Please type 'e' or 'd'.")
        mode = input("Choose operation: 'e' to encrypt, 'd' to decrypt: ").lower()
    text = input("Enter your text: ")
    shift = int(input("Enter shift amount (number): "))
    output = caesar_cipher(text, shift, mode)
    label = "Encrypted" if mode == 'e' else "Decrypted"
    print(f"\n{label} Output: {output}")
if __name__ == "__main__":
    main()
