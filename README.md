# ModuLENS

### RSA Cryptanalysis and Vulnerability Analysis Toolkit

ModuLENS is a Python-based educational toolkit designed to study RSA cryptography, identify weaknesses in RSA implementations, and demonstrate selected RSA cryptanalysis techniques.

The project aims to develop a modular system that accepts RSA parameters, analyzes potential vulnerabilities, and provides information about applicable cryptanalytic techniques.

## Project Objectives

- Implement the mathematical foundations of RSA from scratch.
- Understand and demonstrate common RSA vulnerabilities.
- Develop individual modules for different RSA cryptanalysis techniques.
- Build an automated RSA vulnerability analysis system.
- Generate understandable reports describing detected weaknesses and analysis results.

## Technologies Used

- **Programming Language:** Python
- **Version Control:** Git and GitHub
- **Development Environment:** Ubuntu Linux
- **Libraries:** Python standard library

RSA mathematical operations are implemented using Python's built-in integer arithmetic and custom mathematical functions rather than cryptographic libraries.

## Project Structure

```text
ModuLENS/
│
├── attacks/
│   ├── fermat.py
│   ├── pollard_rho.py
│   ├── wiener.py
│   ├── common_modulus.py
|   ├── low_public_exponent.py
│   └── gcd_attack.py
│
├── keys/
│   └── public_key.json
│
├── math_utils.py
├── rsa_core.py
├── key_generator.py
├── signature.py
├── analyzer.py
├── parser.py
├── reporter.py
├── main.py
│
├── test_signature.py
├── testcommon.py
├── testgcd.py
├── testpollard.py
├── testweiner.py
├── testfermat.py
├── testlow_public_expo.py
│
├── .gitignore
└── README.md
```

## Implemented Components

### 1. RSA Mathematical Foundations

The project includes implementations of fundamental mathematical operations required for RSA:

- Greatest Common Divisor (GCD)
- Extended Euclidean Algorithm
- Modular Exponentiation
- Modular Multiplicative Inverse
- RSA key generation
- RSA encryption and decryption
- RSA signature operations

### 2. RSA Cryptanalysis Techniques

The following techniques have been explored and implemented as individual modules:

| Technique             | Description                                                                               |
| --------------------- | ----------------------------------------------------------------------------------------- |
| Fermat Factorization  | Factorization when the prime factors are sufficiently close                               |
| Pollard's Rho         | Integer factorization using a probabilistic algorithm                                     |
| GCD Attack            | Detecting shared prime factors between RSA moduli                                         |
| Wiener Attack         | Exploiting an unusually small private exponent                                            |
| Common Modulus Attack | Recovering a message when the same modulus is used with suitable coprime public exponents |
| Low Public Exponent Attack | Small exponent lets roots recover plaintext|

These implementations are being tested independently before integration into the automated analysis pipeline.

## Running the Tests

Run the individual test scripts from the project root directory:

```bash
python testgcd.py
python testpollard.py
python testweiner.py
python testcommon.py
python testlow_public_expo.py
python test_signature.py
```

Make sure Python is installed and the project dependencies, if any, are available.

## Current Development Status

The project is currently under development.

Completed work includes:

- Implementation of fundamental RSA mathematical operations.
- RSA key generation.
- RSA signature functionality.
- Development of individual RSA cryptanalysis modules.
- Initial testing of selected attacks.

The automated vulnerability diagnosis and complete command-line integration are still under development.

## Future Work

- Integrate individual attack modules into a unified analyzer.
- Improve RSA parameter parsing.
- Develop automated vulnerability detection.
- Generate structured analysis reports.
- Improve error handling and test coverage.
- Extend the toolkit with additional RSA cryptanalysis techniques.

## Author

Yogesh Gupta


*ModuLENS — Understanding RSA Through Cryptanalysis.*
