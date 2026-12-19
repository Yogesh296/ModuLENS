import hashlib
from math_utils import mod_exp

def hash_message(message):
    digest = hashlib.sha256(message.encode()).digest()
    return digest
#converting message first into bytes then into sha256

def encode_hash(message,key_size):
    digest = hash_message(message)

    #SHA-256 prefix
    prefix = bytes.fromhex("3031300d060960864801650304020105000420")
    digest_info = prefix + digest

    #length of RSA modulus in bytes
    padding_length = key_size - len(digest_info) - 3

    if padding_length<8:
        raise ValueError("RSA key too small")

    paddiing_bytes = padding_length * b"\xff"

    encoded_message = (b"\x00\x01" + paddiing_bytes + b"\x00" + digest_info)

    return int.from_bytes(encoded_message, "big")

def sign_message(message, d, n):
    k = (n.bit_length() + 7) // 8

    encoded = encode_hash(message, k)

    return mod_exp(encoded, d, n)

def verify_signature(message,signature,n,e):

    k = (n.bit_length()+7) // 8

    if signature<0 or signature>=n:
        return False

    expected = encode_hash(message,k)

    recovered = mod_exp(signature,e,n)

    return recovered == expected