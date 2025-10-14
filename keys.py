# from ecdsa import SigningKey, SECP256k1
# import time

# # Generate a new private key
# sk = SigningKey.generate(curve=SECP256k1)
# vk = sk.verifying_key

# private_key = sk.to_string().hex()
# public_key = vk.to_string().hex()

# # Get current Unix timestamp
# unix_time = int(time.time())

# print("Private key (keep this safe!):", private_key)
# print("Public key (for genesis block):", public_key)
# print("Unix timestamp of key generation:", unix_time)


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






# #!/usr/bin/env python3
# """
# Generate 10 ECDSA (secp256k1) key pairs, print them, and save to CSV.
# This script will attempt to install the 'ecdsa' package if it's missing.

# Usage:
#     python generate_ecdsa_10.py

# Outputs:
#  - Printed list of 10 private/public key pairs (hex).
#  - CSV file saved to ./vwar_key_output/ecdsa_keypairs_10.csv

# Security note:
#  - DO NOT use these generated keys for real funds if you share them publicly.
#  - Generate and keep your keys on a secure, offline machine when possible.
# """
# import sys
# import time
# import csv
# import os
# import traceback

# NUM_KEYS = 10

# def ensure_ecdsa_installed():
#     try:
#         import ecdsa  # noqa: F401
#         return True
#     except Exception:
#         print("The 'ecdsa' package is not installed. Attempting to install it now (pip)...")
#         try:
#             import subprocess
#             subprocess.check_call([sys.executable, "-m", "pip", "install", "--user", "ecdsa"])
#             print("Installed 'ecdsa'. Continuing...")
#             return True
#         except Exception as e:
#             print("Automatic install failed. Please install manually and re-run:")
#             print("    pip install ecdsa")
#             print("Error details:", e)
#             return False

# def generate_keypairs(n=NUM_KEYS):
#     from ecdsa import SigningKey, SECP256k1
#     rows = []
#     for i in range(1, n + 1):
#         sk = SigningKey.generate(curve=SECP256k1)      # private key
#         vk = sk.verifying_key                           # public key
#         private_key_hex = sk.to_string().hex()
#         public_key_hex = vk.to_string().hex()
#         unix_time = int(time.time())
#         rows.append({
#             "index": i,
#             "private_key": private_key_hex,
#             "public_key": public_key_hex,
#             "unix_timestamp": unix_time
#         })
#     return rows

# def print_keypairs(rows):
#     print("\nGenerated ECDSA (secp256k1) keypairs\n-----------------------------------\n")
#     for r in rows:
#         print(f"#{r['index']:02d}")
#         print("  Private key (hex):", r['private_key'])
#         print("  Public key  (hex):", r['public_key'])
#         print("  Unix timestamp   :", r['unix_timestamp'])
#         print()

# def save_to_csv(rows, out_dir="vwar_key_output", filename="ecdsa_keypairs_10.csv"):
#     os.makedirs(out_dir, exist_ok=True)
#     csv_path = os.path.join(out_dir, filename)
#     with open(csv_path, "w", newline="") as f:
#         writer = csv.DictWriter(f, fieldnames=["index", "private_key", "public_key", "unix_timestamp"])
#         writer.writeheader()
#         for r in rows:
#             writer.writerow(r)
#     return csv_path

# def main():
#     try:
#         if not ensure_ecdsa_installed():
#             sys.exit(1)
#         rows = generate_keypairs()
#         print_keypairs(rows)
#         csv_path = save_to_csv(rows)
#         print(f"Saved {len(rows)} keypairs to: {csv_path}")
#         print("\nReminder: These keys were generated on this machine. If you need PEM-format keys or "
#               "wallet-address derivation, I can modify the script to export PEM and/or derive addresses.")
#     except Exception as e:
#         print("An unexpected error occurred:")
#         traceback.print_exc()
#         sys.exit(1)

# if __name__ == "__main__":
#     main()

# from bitcoin import *

# priv = random_key()
# pub = privtopub(priv)
# addr = pubtoaddr(pub)
# print("Private key:", priv)
# print("Public key:", pub)
# print("Address:", addr)

# from bit import Key

# # Generate a new random key
# key = Key()

# print("Private key (WIF):", key.to_wif())
# print("Public key (hex):", key.public_key.hex())
# print("Address:", key.address)

#%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
# import os
# import hashlib
# import base58
# from ecdsa import SigningKey, SECP256k1
# import time
# # -----------------------------
# # CONFIG: USFranc WIF PREFIX
# # -----------------------------
# # Replace 0x80 with your actual USFranc WIF prefix from chainparams.cpp
# WIF_PREFIX = b'\x80'  

# # -----------------------------
# # 1. Generate random 32-byte private key
# # -----------------------------
# private_key_bytes = os.urandom(32)
# private_key_hex = private_key_bytes.hex()
# print("Private key (hex):", private_key_hex)

# # -----------------------------
# # 2. Generate WIF
# # -----------------------------
# # Add prefix and compressed flag (0x01)
# compressed = True
# key_payload = WIF_PREFIX + private_key_bytes
# if compressed:
#     key_payload += b'\x01'

# # Double SHA256 checksum
# checksum = hashlib.sha256(hashlib.sha256(key_payload).digest()).digest()[:4]

# # Encode as Base58Check
# wif_bytes = key_payload + checksum
# wif = base58.b58encode(wif_bytes).decode()
# print("Private key (WIF):", wif)

# # -----------------------------
# # 3. Derive public key (compressed)
# # -----------------------------
# sk = SigningKey.from_string(private_key_bytes, curve=SECP256k1)
# vk = sk.verifying_key

# # Compressed public key
# x = vk.pubkey.point.x()
# y = vk.pubkey.point.y()
# if y % 2 == 0:
#     prefix = b'\x02'
# else:
#     prefix = b'\x03'
# pubkey_bytes = prefix + x.to_bytes(32, byteorder='big')
# pubkey_hex = pubkey_bytes.hex()
# print("Public key (hex):", pubkey_hex)

# # -----------------------------
# # 4. Generate address (Base58Check)
# # -----------------------------
# # USFranc uses P2PKH: RIPEMD160(SHA256(pubkey))
# sha256_pub = hashlib.sha256(pubkey_bytes).digest()
# ripemd160 = hashlib.new('ripemd160')
# ripemd160.update(sha256_pub)
# pubkey_hash = ripemd160.digest()

# # Address prefix: 0x00 for Bitcoin-like, replace if USFranc uses different
# ADDRESS_PREFIX = b'\x00'
# addr_payload = ADDRESS_PREFIX + pubkey_hash

# # Double SHA256 checksum
# addr_checksum = hashlib.sha256(hashlib.sha256(addr_payload).digest()).digest()[:4]

# address_bytes = addr_payload + addr_checksum
# address = base58.b58encode(address_bytes).decode()
# print("Address:", address)
# # Get current Unix timestamp
# unix_time = int(time.time())
# print("Unix timestamp of key generation:", unix_time)











#####################################################

import os
import hashlib
import base58
from ecdsa import SECP256k1, SigningKey
import time
# =======================
# CONFIG - USFranc Prefixes
# =======================
# Litecoin-like structure, modify only if you changed address version bytes in chainparams.cpp
# P2PKH prefix = 48 (0x30) for Litecoin mainnet style
# WIF prefix   = 176 (0xB0) for Litecoin-like private keys
P2PKH_PREFIX = b'\x30'   # address prefix ('L...' or your variant)
WIF_PREFIX   = b'\xB0'   # private key prefix (starts with '6' or 'T' or custom)
# =======================


def sha256(data):
    return hashlib.sha256(data).digest()

def ripemd160(data):
    h = hashlib.new('ripemd160')
    h.update(data)
    return h.digest()

def base58check_encode(prefix, payload):
    data = prefix + payload
    checksum = sha256(sha256(data))[:4]
    return base58.b58encode(data + checksum).decode()

def generate_keypair():
    # Step 1: Generate 32-byte private key
    priv_key = os.urandom(32)
    sk = SigningKey.from_string(priv_key, curve=SECP256k1)
    vk = sk.verifying_key

    # Step 2: Get public key in compressed form
    x = vk.pubkey.point.x()
    y = vk.pubkey.point.y()
    prefix = b'\x02' if y % 2 == 0 else b'\x03'
    pubkey_compressed = prefix + x.to_bytes(32, 'big')

    # Step 3: Hash160 of pubkey
    pubkey_hash = ripemd160(sha256(pubkey_compressed))

    # Step 4: Base58Check encode address
    address = base58check_encode(P2PKH_PREFIX, pubkey_hash)

    # Step 5: WIF encode private key
    wif = base58check_encode(WIF_PREFIX, priv_key + b'\x01')  # \x01 = compressed flag

    return {
        "private_key_hex": priv_key.hex(),
        "private_key_wif": wif,
        "public_key_hex": pubkey_compressed.hex(),
        "address": address
    }
unix_time = int(time.time())

if __name__ == "__main__":
    keypair = generate_keypair()
    print("Private key (hex):", keypair["private_key_hex"])
    print("Private key (WIF):", keypair["private_key_wif"])
    print("Public key (hex):", keypair["public_key_hex"])
    print("Address:", keypair["address"])
    print("Unix timestamp of key generation:", unix_time)
