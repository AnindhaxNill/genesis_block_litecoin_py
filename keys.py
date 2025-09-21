from ecdsa import SigningKey, SECP256k1
import time

# Generate a new private key
sk = SigningKey.generate(curve=SECP256k1)
vk = sk.verifying_key

private_key = sk.to_string().hex()
public_key = vk.to_string().hex()

# Get current Unix timestamp
unix_time = int(time.time())

print("Private key (keep this safe!):", private_key)
print("Public key (for genesis block):", public_key)
print("Unix timestamp of key generation:", unix_time)


# save as derive_key.py
# from ecdsa import SigningKey, SECP256k1
# import hashlib
# import time

# text = "i am anindha mahalanabish. i love my country bangladesh"

# # Step 1: Hash the text
# hashed_text = hashlib.sha256(text.encode()).digest()

# # Step 2: Use hash as private key
# sk = SigningKey.from_string(hashed_text, curve=SECP256k1)
# vk = sk.verifying_key

# private_key = sk.to_string().hex()
# public_key = vk.to_string().hex()

# unix_time = int(time.time())

# print("Private key (keep this safe!):", private_key)
# print("Public key (for genesis block):", public_key)
# print("Unix timestamp of key generation:", unix_time)