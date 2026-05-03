import hashlib

#RSA key generation
p = 5
q = 11

n = p * q
phi = (p - 1) * (q - 1)

e = 3  #public key (must be coprime with phi)

#find private key d
def mod_inverse(e, phi):
    for d in range(1, phi):
        if (e * d) % phi == 1:
            return d
    return None

d = mod_inverse(e, phi)

#HASH FUNCTION
def get_hash(message):
    return int(hashlib.sha256(message.encode()).hexdigest(), 16) % n

#SIGN MESSAGE
def sign(message, d, n):
    msg_hash = get_hash(message)
    signature = pow(msg_hash, d, n)
    return signature

#VERIFY SIGNATURE
def verify(message, signature, e, n):
    msg_hash = get_hash(message)
    decrypted_hash = pow(signature, e, n)
    return msg_hash == decrypted_hash

#TEST
message = "Hello"

print("Original Message:", message)

signature = sign(message, d, n)
print("Digital Signature:", signature)

#verification (correct message)
is_valid = verify(message, signature, e, n)
print("Verification (original message):", is_valid)

#modify message
fake_message = "Hella"  #slight change

is_valid_fake = verify(fake_message, signature, e, n)
print("Verification (modified message):", is_valid_fake)