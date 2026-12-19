from signature import verify_signature,encode_hash
from key_generator import generate_rsa_keys
from math_utils import mod_exp

public_key,private_key = generate_rsa_keys()

n,e = public_key
_,d = private_key

message = "hello bob"

#Verify Orginal message
print(verify_signature(message,signature,n,e))

print(verify_signature("hello alice",signature,n,e))