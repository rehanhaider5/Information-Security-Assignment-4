#simple RSA Implementation (No Libraries)
#first choosing two small prime numbers
p = 3
q = 11

#computing n and phi
n = p * q
phi = (p - 1) * (q - 1)

#choosing public key e
e = 7      #must be coprime with phi

#finding private key d (mod inverse of e mod phi)
def mod_inverse(e, phi):
    for d in range(1, phi):
        if (e * d) % phi == 1:
            return d
    return None

d = mod_inverse(e, phi)

#ENCRYPTION
def encrypt(message, e, n):
    encrypted = []
    for char in message:
        m = ord(char)
        c = (m ** e) % n
        encrypted.append(c)
    return encrypted

#DECRYPTION
def decrypt(cipher, d, n):
    decrypted = ""
    for c in cipher:
        m = (c ** d) % n
        decrypted += chr(m)
    return decrypted

#TESTING
message = "HI"

print("Original Message:", message)

cipher_text = encrypt(message, e, n)
print("Encrypted Message:", cipher_text)

plain_text = decrypt(cipher_text, d, n)
print("Decrypted Message:", plain_text)