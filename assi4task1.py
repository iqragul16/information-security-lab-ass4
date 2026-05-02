# Task 1: RSA Simple Implementation

# Step 1: Choose two small primes
p = 61
q = 53

# Step 2: Compute n and phi
n = p * q
phi = (p - 1) * (q - 1)

# Step 3: Choose e (public key exponent)
e = 17  # must be coprime with phi

# Step 4: Compute d (private key)
d = 0
for i in range(1, phi):
    if (e * i) % phi == 1:
        d = i
        break

print("Public Key:", (e, n))
print("Private Key:", (d, n))

# Encryption function
def encrypt(message):
    cipher = [(ord(char) ** e) % n for char in message]
    return cipher

# Decryption function
def decrypt(cipher):
    plain = [chr((char ** d) % n) for char in cipher]
    return ''.join(plain)

# Test
message = "ALI"
cipher = encrypt(message)
print("Encrypted:", cipher)

decrypted = decrypt(cipher)
print("Decrypted:", decrypted)