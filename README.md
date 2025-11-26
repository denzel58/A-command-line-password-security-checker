# Pwned Password Checker (CLI)

This is a small command-line tool to check whether passwords have appeared in known breaches using the Have I Been Pwned (HIBP) Pwned Passwords API. It uses the k-anonymity range API so plaintext passwords are never sent to the remote service.

## Usage Examples

Check one password interactively:
```powershell
python check_pwned.py -i
```

Check multiple passwords on the command line:
```powershell
python check_pwned.py -p hunter2 -p correcthorsebatterystaple
```

Check passwords from a file (one per line):
```powershell
python check_pwned.py -f passwords.txt
```

Run the optional Flask web UI:
```powershell
python check_pwned.py --web
```

Output as JSON:
```powershell
python check_pwned.py -p hunter2 --json
```

## Security & Design

- **k-anonymity**: Only the first 5 SHA-1 hex characters are sent to the API, so the full password hash never leaves your machine.
- **Password Privacy**: The CLI tool hides actual passwords from output to prevent leaking secrets in logs or shell history.
- **Session Reuse**: When checking multiple passwords, a single HTTP session is reused to avoid repeated TCP/TLS handshakes.
- **Error Handling**: Network errors and API downtime are handled gracefully with informative messages.

## Installation

```powershell
pip install -r requirements.txt
python check_pwned.py --help
```

## Core Skills Demonstrated

- External API integration (Have I Been Pwned Pwned Passwords API)
- Security-minded design (k-anonymity, SHA-1 hashing)
- CLI development with `argparse` (batch input, file input, interactive mode)
- Web framework integration (optional Flask UI)
- Error handling and graceful degradation
- Unit testing with mocked HTTP responses
