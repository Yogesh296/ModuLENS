import secrets
from math_utils import gcd,mod_inverse, mod_exp

def is_probable_prime(n, rounds = 40):
	if n<2:
		return False
	small_primes = [2,3,5,7,11,13,17,19,23,29]
	
	for prime in small_primes:
		if n == prime:
			return True
		if n % prime == 0:
			return False
	
	d = n-1
	s = 0
	
	while d%2 == 0:
		d//=2
		s+=1

#Miller-RAbin Test
	for _ in range(rounds):
		a = secrets.randbelow(n-3)+2
		x = mod_exp(a,d,n)
		if x==1 or x==n-1:
			continue

		for _ in range(s-1):
			x = mod_exp(x,2,n)
		
			if x==n-1:
				break
		else:
			return False
	return True
	
#Generating a large prime

def generate_prime(bits=1024):
	
	while True:

		candidate = secrets.randbits(1024)

		candidate |= (1<< (bits-1))
		candidate |= 1

		if is_probable_prime(candidate):
			return candidate

def generate_rsa_keys(bits=2048):

	p = generate_prime(bits//2)
	q = generate_prime(bits//2)

	while p == q:
		q = generate_prime(bits//2)

	n = p*q
	
	totient_n = (p-1)*(q-1)
	e = 65537
	
	if gcd(e, totient_n) != 1:
		raise ValueError("Invalid public exponent. Generate new primes")
	d = mod_inverse(e,totient_n)

	public_key = (n,e)
	private_key = (n,d)

	return public_key,private_key

def save_keys(public_key, private_key):

    import json
    from pathlib import Path

    folder = Path("keys")
    folder.mkdir(exist_ok=True)

    n, e = public_key
    _, d = private_key

    public_data = {
        "n": hex(n),
        "e": hex(e)
    }

    private_data = {
        "n": hex(n),
        "d": hex(d)
    }

    with open(folder / "public_key.json", "w") as f:
        json.dump(public_data, f, indent=4)

    with open(folder / "private_key.json", "w") as f:
        json.dump(private_data, f, indent=4)

    print("RSA keys generated and saved successfully!")

def sign_message(message: bytes, private_key: tuple) -> int:
    """Signs a message using the private key."""
    d, n = private_key
    # Hash the message using SHA-256 and convert to integer
    digest = hashlib.sha256(message).digest()
    hash_int = int.from_bytes(digest, byteorder="big")

    # Signature = (hash ^ d) mod n
    signature = pow(hash_int, d, n)
    return signature


def verify_signature(message: bytes, signature: int, public_key: tuple) -> bool:
    """Verifies an RSA signature using the public key."""
    e, n = public_key
    digest = hashlib.sha256(message).digest()
    expected_hash_int = int.from_bytes(digest, byteorder="big")

    # Decrypt signature = (signature ^ e) mod n
    decrypted_hash_int = pow(signature, e, n)

    return expected_hash_int == decrypted_hash_int

if __name__ == "__main__":

    public_key, private_key = generate_rsa_keys()

    print("Public Key:", public_key)
    print("Private Key:", private_key)

    save_keys(public_key, private_key)