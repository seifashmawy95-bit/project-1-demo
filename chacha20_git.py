from Crypto.Cipher import ChaCha20
from Crypto.Random import get_random_bytes

print("ChaCha20 Encryption and Decryption")

while True:
    message = input("Enter your message: ")

    if not message.strip():
        print("Please enter a message.\n")
        continue

    key = get_random_bytes(32)
    nonce = get_random_bytes(12)
    plaintext = message.encode("utf-8")

    cipher_encrypt = ChaCha20.new(key=key, nonce=nonce)
    ciphertext = cipher_encrypt.encrypt(plaintext)

    print("\nOriginal message:", message)
    print("Ciphertext (hex):", ciphertext.hex())

    cipher_decrypt = ChaCha20.new(key=key, nonce=nonce)
    decrypted_text = cipher_decrypt.decrypt(ciphertext).decode("utf-8")
    print("Decrypted message:", decrypted_text)

    if decrypted_text == message:
        print("Success! The messages match.")
    else:
        print("Something went wrong. The messages do not match.")

    again = input("\nTry another message? (y/n): ").strip().lower()
    if again != "y":
        break

print("Program finished.")
