import math

def generate_keys(p, q, e):
    n = p * q
    phi = (p - 1) * (q - 1)

    if math.gcd(e, phi) != 1:
        raise ValueError(f"Error: 'e' ({e}) is not coprime with phi ({phi}).")

    d = pow(e, -1, phi)
    
    return (e, n), (d, n)

def encrypt(message, public_key):
    e, n = public_key
    return [pow(ord(char), e, n) for char in message]

def decrypt(ciphertext, private_key):
    d, n = private_key
    return ''.join(chr(pow(char, d, n)) for char in ciphertext)

def main():
    print("\n===== Simple RSA Implementation =====")
    
    try:
        p = int(input("Enter prime p: "))
        q = int(input("Enter prime q: "))
        e = int(input("Enter public exponent e: "))

        public_key, private_key = generate_keys(p, q, e)
        
        print(f"\nPublic Key  (e, n): {public_key}")
        print(f"Private Key (d, n): {private_key}")

        message = input("\nEnter message to encrypt: ")
        
        cipher = encrypt(message, public_key)
        print(f"Encrypted (Ciphertext): {cipher}")

        decrypted = decrypt(cipher, private_key)
        print(f"Decrypted (Original):   {decrypted}")

    except ValueError as err:
        print(err)
    except Exception as ex:
        print(f"An unexpected error occurred: {ex}")

if __name__ == "__main__":
    main()
