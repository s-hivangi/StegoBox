from cryptography.fernet import Fernet
from PIL import Image

# use SAME key always
key = b'ECVUH3WVZAZVlcaJi4145SwGF2pFHrW1vMXmdB8mtW8='
cipher = Fernet(key)


def encrypt_message(message):
    return cipher.encrypt(message.encode())


def decrypt_message(encrypted_message):
    return cipher.decrypt(encrypted_message).decode()


def encode_image(image_path, message):
    img = Image.open(image_path)
    encoded = img.copy()
    width, height = img.size

    message += "###"
    message_bits = ''.join(format(ord(i), '08b') for i in message)

    index = 0
    for row in range(height):
        for col in range(width):
            pixel = list(img.getpixel((col, row)))
            for n in range(3):
                if index < len(message_bits):
                    pixel[n] = pixel[n] & ~1 | int(message_bits[index])
                    index += 1
            encoded.putpixel((col, row), tuple(pixel))

    encoded.save("encoded.png")
    print("Message hidden in encoded.png")


def decode_image(image_path):
    img = Image.open(image_path)
    width, height = img.size
    
    binary_data = ""
    message = ""

    for row in range(height):
        for col in range(width):
            pixel = list(img.getpixel((col, row)))
            
            for n in range(3):
                binary_data += str(pixel[n] & 1)
                
                if len(binary_data) == 8:
                    char = chr(int(binary_data, 2))
                    message += char
                    binary_data = ""
                    
                    if message.endswith("###"):
                        return message[:-3]


if __name__ == "__main__":
    print("1. Encode message")
    print("2. Decode message")

    choice = input("Enter choice: ")

    if choice == "1":
        secret = input("Enter message: ")
        encrypted = encrypt_message(secret)
        encode_image("image.png", encrypted.decode())

    elif choice == "2":
        extracted = decode_image("encoded.png")
        decrypted = decrypt_message(extracted.encode())
        print("Hidden message:", decrypted)

    else:
        print("Invalid choice")