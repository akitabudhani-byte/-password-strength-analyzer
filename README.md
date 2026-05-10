# 🛡️ Password Strength Analyzer

A CLI-based cybersecurity tool built in Python that analyzes password strength and checks for data breaches in real-time.

## ✨ Features

- ✅ Password complexity analysis (length, uppercase, lowercase, numbers, special characters)
- ✅ Real-time data breach detection via HaveIBeenPwned API
- ✅ Entropy-based crack time estimation
- ✅ Cryptographically secure password generator
- ✅ Common password detection
- ✅ Color-coded terminal output

## 🔧 Installation

```bash
pip install colorama pwinput requests
```

## 🚀 Usage

```bash
python3 analyzer.py
```

## 📚 Libraries Used

| Library | Purpose |
|---------|---------|
| `re` | Regex-based pattern matching |
| `hashlib` | SHA1 hashing for breach detection |
| `requests` | API calls to HaveIBeenPwned |
| `secrets` | Cryptographically secure password generation |
| `colorama` | Color-coded terminal output |
| `pwinput` | Secure password input masking |

## 🔐 Security Concepts

- **k-anonymity** — Only first 5 characters of SHA1 hash sent to API
- **OWASP Guidelines** — Password complexity requirements
- **Dictionary Attack Prevention** — Common password detection

## 👩‍💻 Author

**Ankita Budhani** — Cybersecurity Student
