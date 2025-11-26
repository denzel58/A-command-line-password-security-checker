# Getting Started with Pwned Password Checker

## Installation (5 minutes)

### Prerequisites
- Python 3.8 or higher
- PowerShell (on Windows)

### Step 1: Install Dependencies

```powershell
pip install -r requirements.txt
```

This installs:
- `requests` — HTTP library for API calls
- `Flask` — Web framework (optional)
- `pytest` — Testing framework (for development)

### Step 2: Verify Installation

```powershell
python -c "import pwned_checker; print('✓ Installation successful')"
```

Or run the demo:

```powershell
python demo.py
```

## Running Your First Check

### Option 1: Single Password (Simplest)

```powershell
python check_pwned.py -p "hunter2"
```

**Output:**
```
[1] Found 50476 times — consider changing it.
```

### Option 2: Interactive Mode (Most Secure)

```powershell
python check_pwned.py -i
```

**Interactive session:**
```
Password (empty to finish): [type your password here]
[1] Found X times — consider changing it.
Password (empty to finish): [type another password]
[2] Not found in known breaches.
Password (empty to finish): [press Enter to exit]
```

### Option 3: Batch from File (Most Efficient)

Create a file `my_passwords.txt`:
```
hunter2
password123
mysecretpassword
```

Then run:
```powershell
python check_pwned.py -f my_passwords.txt
```

**Output:**
```
[1] Found 50476 times — consider changing it.
[2] Found 2031380 times — consider changing it.
[3] Not found in known breaches.
```

## Common Use Cases

### Use Case 1: Check a List of Passwords

```powershell
python check_pwned.py -p pass1 -p pass2 -p pass3
```

### Use Case 2: Save Results to JSON

```powershell
python check_pwned.py -f passwords.txt --json > results.json
```

Inspect the JSON:
```powershell
Get-Content results.json | ConvertFrom-Json
```

### Use Case 3: Web UI for Non-Technical Users

```powershell
python check_pwned.py --web
```

Open browser to: `http://127.0.0.1:5000`

### Use Case 4: Run Tests

```powershell
python -m pytest tests/ -v
```

## Understanding the Output

### ✅ Password Not Found (Safe)
```
[1] Not found in known breaches.
```
Password hasn't appeared in major data breaches. ✓

### ⚠️ Password Found (Action Required)
```
[2] Found 50476 times — consider changing it.
```
Password appeared in 50,476 data breaches. Change it immediately!

### ❌ Error Checking
```
[3] Error checking (API/network).
```
Network problem or HIBP API temporary downtime. Try again later.

## Security Tips

1. **Use Interactive Mode** (-i) for maximum privacy
   - Passwords are never visible in shell history
   - Type them once, results only show counts

2. **Avoid Command-Line Arguments** for sensitive passwords
   - `-p password` may be visible in process lists
   - Use `-i` or `-f` instead

3. **Check Regularly**
   - New data breaches discovered daily
   - Check passwords at least once per month
   - Change any found passwords immediately

4. **Use Strong Passwords**
   - Mix uppercase, lowercase, numbers, symbols
   - At least 16 characters recommended
   - Use a password manager (Bitwarden, 1Password, etc.)

## Troubleshooting

### Problem: "ModuleNotFoundError: No module named 'requests'"

**Solution:**
```powershell
pip install requests
```

### Problem: "Connection refused" or "Network error"

**Possible causes:**
- No internet connection
- HIBP API temporarily down
- Firewall blocking requests

**Solution:**
- Check internet connection
- Try again in a few minutes
- Test with: `python -c "import requests; print(requests.get('https://haveibeenpwned.com').status_code)"`

### Problem: "File not found" error

**Solution:**
- Ensure the password file exists in the current directory
- Use full path if in another directory:
  ```powershell
  python check_pwned.py -f "C:\Users\YourName\passwords.txt"
  ```

### Problem: Flask not found (if using --web)

**Solution:**
```powershell
pip install Flask
```

## Next Steps

1. **Read the full guide:**
   ```powershell
   Get-Content GUIDE.md
   ```

2. **Explore advanced features:**
   ```powershell
   Get-Content ADVANCED_USAGE.md
   ```

3. **Understand the architecture:**
   ```powershell
   Get-Content PROJECT_STRUCTURE.md
   ```

4. **Run tests to learn the code:**
   ```powershell
   python -m pytest tests/ -v
   ```

## Quick Reference

| Command | Purpose |
|---------|---------|
| `python check_pwned.py -p "pwd"` | Check single password |
| `python check_pwned.py -i` | Interactive mode |
| `python check_pwned.py -f file.txt` | Batch check from file |
| `python check_pwned.py -f file.txt --json` | JSON output |
| `python check_pwned.py --web` | Run web UI |
| `python -m pytest tests/ -v` | Run tests |
| `python demo.py` | Run interactive demo |
| `python check_pwned.py -h` | Show help |

---

## 🎓 What You're Learning

This project teaches:
- **API Integration** — How to work with external services
- **Security** — Privacy-preserving design (k-anonymity)
- **CLI Development** — Building command-line tools
- **Error Handling** — Graceful failure modes
- **Testing** — Unit testing with mocked responses
- **Web Frameworks** — Optional Flask UI

## 🔗 Resources

- **Have I Been Pwned:** https://haveibeenpwned.com/
- **HIBP API Docs:** https://haveibeenpwned.com/API/v3
- **Python Requests:** https://requests.readthedocs.io/
- **Flask:** https://flask.palletsprojects.com/
- **Pytest:** https://docs.pytest.org/

---

**Ready to check your passwords?**

```powershell
python check_pwned.py -i
```

Stay secure! 🔒
