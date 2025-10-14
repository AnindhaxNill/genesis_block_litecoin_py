import hashlib
import struct
import time
import sys
import argparse
import scrypt
from construct import Struct, Bytes, Byte, Int32ul

# ================= Genesis Block Generator ===================

def main():
    options = get_args()
    algorithm = get_algorithm(options)

    input_script = create_input_script(options.timestamp)
    output_script = create_output_script(options.pubkey)

    tx = create_transaction(input_script, output_script, options)
    hash_merkle_root = hashlib.sha256(hashlib.sha256(tx).digest()).digest()

    print_block_info(options, hash_merkle_root)

    block_header = create_block_header(hash_merkle_root, options.time, options.bits, options.nonce)
    genesis_hash, nonce = generate_hash(block_header, algorithm, options.nonce, options.bits)
    announce_found_genesis(genesis_hash, nonce, hash_merkle_root, options)


# -------------------- Command line args ----------------------
def get_args():
    parser = argparse.ArgumentParser(description="Genesis block generator")
    parser.add_argument("-t", "--time", dest="time", default=int(time.time()), type=int)
    parser.add_argument("-z", "--timestamp", dest="timestamp",
                        default="The Times 03/Jan/2009 Chancellor on brink of second bailout for banks",
                        type=str)
    parser.add_argument("-n", "--nonce", dest="nonce", default=0, type=int)
    parser.add_argument("-a", "--algorithm", dest="algorithm", default="SHA256",
                        help="PoW algo: [SHA256|scrypt]")
    parser.add_argument("-p", "--pubkey", dest="pubkey",
                        default="04678afdb0fe5548271967f1a67130b7105cd6a828e03909a67962e0ea1f61deb649f6bc3f4cef38c4f35504e51ec112de5c384df7ba0b8d578a4c702b6bf11d5f")
    parser.add_argument("-v", "--value", dest="value", default=5000000000, type=int)
    parser.add_argument("-b", "--bits", dest="bits", type=lambda x: int(x, 0))  # hex or int

    args = parser.parse_args()
    if not args.bits:
        args.bits = 0x1e0ffff0 if args.algorithm.lower() == "scrypt" else 0x1d00ffff
    return args


# ------------------- Algorithm selection ---------------------
def get_algorithm(options):
    if options.algorithm.upper() in ["SHA256", "SCRYPT"]:
        return options.algorithm.upper()
    else:
        sys.exit("Error: Algorithm must be SHA256 or scrypt")


# ------------------- Scripts -------------------------------
def create_input_script(psz_timestamp):
    psz_bytes = psz_timestamp.encode("utf-8")
    psz_prefix = b'' if len(psz_bytes) <= 76 else bytes.fromhex("4c")
    script_prefix = bytes.fromhex("04ffff001d0104") + psz_prefix + bytes([len(psz_bytes)])
    return script_prefix + psz_bytes


def create_output_script(pubkey_hex):
    pubkey_bytes = bytes.fromhex(pubkey_hex)
    script_len = bytes([len(pubkey_bytes)])
    OP_CHECKSIG = bytes.fromhex("ac")
    return script_len + pubkey_bytes + OP_CHECKSIG


# ------------------- Transaction ---------------------------
def create_transaction(input_script, output_script, options):
    transaction = Struct(
        "version" / Bytes(4),
        "num_inputs" / Byte,
        "prev_output" / Bytes(32),
        "prev_out_idx" / Int32ul,
        "input_script_len" / Byte,
        "input_script" / Bytes(len(input_script)),
        "sequence" / Int32ul,
        "num_outputs" / Byte,
        "out_value" / Bytes(8),
        "output_script_len" / Byte,
        "output_script" / Bytes(len(output_script)),
        "locktime" / Int32ul,
    )
    tx_obj = dict(
        version=struct.pack('<I', 1),
        num_inputs=1,
        prev_output=b'\x00' * 32,
        prev_out_idx=0xFFFFFFFF,
        input_script_len=len(input_script),
        input_script=input_script,
        sequence=0xFFFFFFFF,
        num_outputs=1,
        out_value=struct.pack('<q', options.value),
        output_script_len=len(output_script),
        output_script=output_script,
        locktime=0
    )
    return transaction.build(tx_obj)


# ------------------- Block Header --------------------------
def create_block_header(hash_merkle_root, time_, bits, nonce):
    block_header = Struct(
        "version" / Bytes(4),
        "prev_block" / Bytes(32),
        "merkle_root" / Bytes(32),
        "time" / Bytes(4),
        "bits" / Bytes(4),
        "nonce" / Bytes(4),
    )
    header_obj = dict(
        version=struct.pack('<I', 1),
        prev_block=b'\x00' * 32,
        merkle_root=hash_merkle_root,
        time=struct.pack('<I', time_),
        bits=struct.pack('<I', bits),
        nonce=struct.pack('<I', nonce)
    )
    return block_header.build(header_obj)


# ------------------- Mining -------------------------------
def generate_hash(data_block, algorithm, start_nonce, bits):
    print('Searching for genesis hash..')
    nonce = start_nonce
    last_updated = time.time()
    target = (bits & 0xffffff) * 2 ** (8 * ((bits >> 24) - 3))

    while True:
        sha256_hash, header_hash = generate_hashes_from_block(data_block, algorithm)
        last_updated = calculate_hashrate(nonce, last_updated)
        if int.from_bytes(header_hash, "big") < target:
            return sha256_hash, nonce
        nonce += 1
        data_block = data_block[:-4] + struct.pack('<I', nonce)


def generate_hashes_from_block(data_block, algorithm):
    sha256_hash = hashlib.sha256(hashlib.sha256(data_block).digest()).digest()[::-1]
    if algorithm == 'SCRYPT':
        header_hash = scrypt.hash(data_block, data_block, 1024, 1, 1, 32)[::-1]
    else:
        header_hash = sha256_hash
    return sha256_hash, header_hash


def calculate_hashrate(nonce, last_updated):
    if nonce % 100000 == 99999:
        now = time.time()
        hashrate = round(100000 / (now - last_updated))
        sys.stdout.write(f"\r{hashrate} hash/s")
        sys.stdout.flush()
        return now
    return last_updated


# ------------------- Output -------------------------------
def print_block_info(options, hash_merkle_root):
    print("algorithm:", options.algorithm)
    print("merkle root:", hash_merkle_root[::-1].hex())
    print("pszTimestamp:", options.timestamp)
    print("pubkey:", options.pubkey)
    print("time:", options.time)
    print("bits:", hex(options.bits))


def announce_found_genesis(genesis_hash, nonce, merkle_root, options):
    print("\n===== GENESIS BLOCK FOUND =====")
    print("nonce:", nonce)
    print("genesis hash:", genesis_hash.hex())
    print("merkle root:", merkle_root[::-1].hex())

    # Extra: Auto chainparams.cpp snippet
    print("\n---- chainparams.cpp snippet ----")
    print(f'genesis = CreateGenesisBlock({options.time}, {nonce}, {hex(options.bits)}, 1, {options.value};')
    print('consensus.hashGenesisBlock = genesis.GetHash();')
    print(f'assert(consensus.hashGenesisBlock == uint256S("0x{genesis_hash.hex()}"));')
    print(f'assert(genesis.hashMerkleRoot == uint256S("0x{merkle_root[::-1].hex()}"));')
    print("--------------------------------")


# ===========================================================
if __name__ == "__main__":
    main()
