# Caesar Cipher - Encrypt & Decrypt Tool

A Python CLI tool that encrypts and decrypts text using the Caesar cipher, a classic substitution cipher that shifts each letter by a fixed number of positions in the alphabet.

Built as Project 2 of the DecodeLabs Cyber Security Internship (2026 batch) — the "Cryptographic Phase."

## How it works

Every character has a numeric code behind it (ASCII). Encryption shifts that number by a chosen key, wrapping around the alphabet using modular arithmetic (`% 26`) so `Z` shifted forward loops back to `A`. Decryption reverses the process using the same key, since Caesar cipher is a **symmetric** cipher — one key both locks and unlocks the text.

```
E(x) = (x + shift) % 26      — encrypt
D(x) = (x - shift) % 26      — decrypt
```

## Features

- Encrypts and decrypts full text, not just single letters
- Correctly handles uppercase and lowercase separately
- Leaves spaces, punctuation, and numbers untouched (they aren't shifted)
- Supports negative shifts
- Interactive CLI that shows original, encrypted, and decrypted text side by side
- Full automated test suite (`unittest`) covering wraparound, case handling, non-letters, round-trips, and edge cases

## Usage

```bash
python3 caesar_cipher.py
```

You'll be prompted for text and a shift key (any whole number, positive or negative). Type `quit` to exit.

Example:
```
Enter text to encrypt: Hello, World!
Enter shift key (a number): 3

Original:   Hello, World!
Encrypted:  Khoor, Zruog!
Decrypted:  Hello, World!
```

## Running the tests

```bash
python3 -m unittest test_caesar_cipher.py -v
```

All 8 tests should pass, covering: basic shift, alphabet wraparound, lowercase handling, non-letter characters, full-sentence encryption, encrypt/decrypt round-trip, negative shifts, and empty strings.

## Design notes

- `encrypt_char()` handles the core letter-shifting math for a single character.
- `encrypt_text()` reuses `encrypt_char()` in a loop to process a whole string — no duplicated logic.
- `decrypt_text()` reuses `encrypt_text()` with a negated shift, since subtracting a shift is mathematically the same as adding its negative — this avoids writing a second, separate decryption algorithm.

## A note on security

The Caesar cipher is a **teaching tool, not real-world security** — with only 25 possible keys, it can be brute-forced instantly, and even without trying every key, it's breakable via frequency analysis (common letters like `E` keep their relative frequency after shifting, giving away the pattern). Modern encryption (like AES) solves this with much larger key spaces and techniques that don't preserve those patterns.

## Author

Makuei Geu Makuei — Cybersecurity specialist, co-founder of [Hol Community Library and Digital Solutions](https://github.com/Makuei50), Kakuma Refugee Camp, Kenya.