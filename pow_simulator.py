import hashlib
import time

def mine_block(block_number, transactions, previous_hash, difficulty):
    prefix = '0' * difficulty
    nonce = 0
    start_time = time.time()
    while True:
        text = f"{block_number}{transactions}{previous_hash}{nonce}"
        hash_result = hashlib.sha256(text.encode()).hexdigest()
        if hash_result.startswith(prefix):
            end_time = time.time()
            print(f"Block mined! Nonce: {nonce}, Hash: {hash_result}, Time: {end_time - start_time}s")
            return nonce
        nonce += 1

# Example
mine_block(1, "Tx1, Tx2", "000000", 4)
