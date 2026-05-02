# Task 2: Digital Signature

import hashlib

# Same RSA keys (from Task 1)
p = 61
q = 53
n = p * q
phi = (p - 1) * (q - 1)
e = 17

d = 0
for i in range(1, phi):
    if (e * i) % phi == 1:
        d = i
        break

# Hash function
def get_hash(message):
    return int(hashlib.sha256(message.encode()).hexdigest(), 16)

# Sign message
def sign(message):
    hashed = get_hash(message)
    signature = pow(hashed, d, n)
    return signature

# Verify signature
def verify(message, signature):
    hashed = get_hash(message)
    check = pow(signature, e, n)
    return hashed % n == check % n

# Test
msg = "HELLO"

signature = sign(msg)
print("Signature:", signature)

print("Verification:", verify(msg, signature))

# Modify message
fake_msg = "HELLOO"
print("Verification after change:", verify(fake_msg, signature))