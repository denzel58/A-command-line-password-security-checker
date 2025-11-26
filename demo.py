#!/usr/bin/env python3
"""
Quick integration demo for the Pwned Password Checker project.

This script demonstrates the key features without requiring the full
interactive setup.
"""

import sys
import os

# Add current directory to path for imports
sys.path.insert(0, os.path.dirname(__file__))

from pwned_checker.hibp import sha1_hash, check_password


def demo():
    print("=" * 60)
    print("Pwned Password Checker - Integration Demo")
    print("=" * 60)
    
    # Demo 1: SHA-1 Hashing
    print("\n[Demo 1] SHA-1 Hashing")
    password = "hunter2"
    h = sha1_hash(password)
    print(f"Password: {password}")
    print(f"SHA-1:    {h}")
    print(f"Prefix (sent to API): {h[:5]}")
    print(f"Suffix (matched locally): {h[5:]}")
    
    # Demo 2: API Check
    print("\n[Demo 2] API Check - Common Passwords")
    test_passwords = ["hunter2", "password", "123456"]
    for pwd in test_passwords:
        try:
            count = check_password(pwd)
            if count > 0:
                print(f"  '{pwd}': FOUND {count:,} times ⚠️")
            else:
                print(f"  '{pwd}': Not found ✓")
        except Exception as e:
            print(f"  '{pwd}': Error - {e}")
    
    # Demo 3: Unique Password
    print("\n[Demo 3] Checking a Unique Password")
    unique_pwd = "SuperSecure2024!UniqueCombo#$%"
    try:
        count = check_password(unique_pwd)
        if count == 0:
            print(f"  '{unique_pwd}': Not found ✓")
            print("  This is a good strong password!")
        else:
            print(f"  '{unique_pwd}': Found {count} times")
    except Exception as e:
        print(f"  Error: {e}")
    
    print("\n" + "=" * 60)
    print("Demo Complete!")
    print("\nNext steps:")
    print("  1. Check passwords interactively:")
    print("     python check_pwned.py -i")
    print("  2. Batch check from file:")
    print("     python check_pwned.py -f sample_passwords.txt")
    print("  3. Run the web UI:")
    print("     python check_pwned.py --web")
    print("=" * 60)


if __name__ == "__main__":
    demo()
