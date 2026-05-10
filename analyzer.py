import hashlib
import requests
import secrets
import string
import pwinput
import re
from colorama import Fore, init

init(autoreset=True)

COMMON_PASSWORDS = [
    "password", "password123", "123456", "123456789",
    "qwerty", "abc123", "iloveyou", "admin", "letmein",
    "welcome", "monkey", "dragon", "master", "sunshine"
]

def generate_password():
    characters = (
        string.ascii_uppercase +
        string.ascii_lowercase +
        string.digits +
        string.punctuation
    )
    password = ''.join(secrets.choice(characters) for i in range(16))
    return password
def crack_time(password):
    charset = 0
    if re.search(r'[a-z]', password):
        charset += 26
    if re.search(r'[A-Z]', password):
        charset += 26
    if re.search(r'[0-9]', password):
        charset += 10
    if re.search(r'[@#$%^&*!]', password):
        charset += 32

    combinations = charset ** len(password)
    seconds = combinations / 1_000_000_000

    if seconds < 60:
        return f"Less than a minute ⚡"
    elif seconds < 3600:
        return f"{int(seconds/60)} minutes ⏱"
    elif seconds < 86400:
        return f"{int(seconds/3600)} hours ⏱"
    elif seconds < 31536000:
        return f"{int(seconds/86400)} days 📅"
    elif seconds < 3153600000:
        return f"{int(seconds/31536000)} years 📅"
    else:
        return f"{int(seconds/31536000):,} years 🔒"

def check_breach(password):
    sha1 = hashlib.sha1(password.encode()).hexdigest().upper()
    prefix = sha1[:5]
    suffix = sha1[5:]
    
    response = requests.get(f"https://api.pwnedpasswords.com/range/{prefix}")
    
    for line in response.text.splitlines():
        hash_suffix, count = line.split(':')
        if hash_suffix == suffix:
            return int(count)
    
    return 0
def print_banner():
    print(Fore.CYAN + "=" * 40)
    print(Fore.CYAN + "PASSWORD STRENGTH ANALYZER".center(40))
    print(Fore.CYAN + "Cybersecurity Tool".center(40))
    print(Fore.CYAN + "=" * 40)

def analyze_password(password):
    if password.lower() in COMMON_PASSWORDS:
        print(Fore.RED + "  ✗ CRITICAL: This is a commonly used password!")
        print(Fore.RED + "  ✗ It can be cracked instantly - change it immediately!")
        return
    score = 0

    if len(password) >= 8:
        print(Fore.GREEN + "  ✓ Password meets length requirement")
        score += 1
    else:
        print(Fore.RED + "  ✗ Length validation failed - password must be at least 8 characters long")

    if re.search(r'[A-Z]', password):
        print(Fore.GREEN + "  ✓ Uppercase letter requirement satisfied")
        score += 1
    else:
        print(Fore.RED + "  ✗ No uppercase letter detected - include at least one uppercase letter (A-Z)")

    if re.search(r'[a-z]', password):
        print(Fore.GREEN + "  ✓ Lowercase letter requirement satisfied")
        score += 1
    else:
        print(Fore.RED + "  ✗ No lowercase letter detected - include at least one lowercase letter (a-z)")

    if re.search(r'[0-9]', password):
        print(Fore.GREEN + "  ✓ Numeric character requirement satisfied")
        score += 1
    else:
        print(Fore.RED + "  ✗ No numeric character detected - include at least one number (0-9)")

    if re.search(r'[@#$%^&*!]', password):
        print(Fore.GREEN + "  ✓ Special character requirement satisfied")
        score += 1
    else:
        print(Fore.RED + "  ✗ No special character detected - include at least one special character (@#$%^&*!)")

    print(Fore.CYAN + "\n  ────── Strength Score ──────")
    print(f"  Score : {score}/5")
    print(Fore.CYAN + f"  ⏱ Estimated crack time: {crack_time(password)}")  
    print(Fore.CYAN + "\n  🔍 Checking password in data breaches...")
    breach_count = check_breach(password)
    if breach_count > 0:
        print(Fore.RED + f"  ⚠ WARNING: Found in {breach_count:,} data breaches!")
    else:
        print(Fore.GREEN + "  ✓ Password not found in any known data breaches!")    
    if score == 5:
        print(Fore.GREEN + "  ★ STRONG PASSWORD - Great job!")
    elif score >= 3:
        print(Fore.YELLOW + "  ⚠ MEDIUM PASSWORD - Improve it!")
    else:
        print(Fore.RED + "  ✗ WEAK PASSWORD - Change it immediately!")
        suggest = input(Fore.CYAN + "\n  💡 Want a suggested strong password? (y/n): ")
        if suggest.lower() == 'y':
            new_password = generate_password()
            print(Fore.GREEN + f"\n  💡 Suggested strong password: {new_password}")
            print(Fore.CYAN + f"  ⏱ Crack time: {crack_time(new_password)}")
        else:
            print(Fore.YELLOW + "  ⚠ Please try again with a stronger password!")
print_banner()
while True:
    password = pwinput.pwinput("Enter Your Password: ", mask="*")

    if password == "":
        print(Fore.RED + "  ✗ Password cannot be empty!")
        continue

    analyze_password(password)

    again = input(Fore.CYAN + "\n  Analyze another password? (y/n): ")
    while again.lower() not in ['y', 'n']:
        print(Fore.RED + "  ✗ Please enter y or n only!")
        again = input(Fore.CYAN + "  Analyze another password? (y/n): ")

    if again.lower() == 'n':
        print(Fore.GREEN + "\n  Stay secure! Goodbye! 🛡️")
        break
