# Advanced Usage & Features

## Command-Line Examples

### Single Password Check
```powershell
python check_pwned.py -p "mypassword"
```

### Multiple Passwords at Once
```powershell
python check_pwned.py -p "hunter2" -p "correcthorsebatterystaple" -p "supersecret123"
```

### Batch Check from File
```powershell
python check_pwned.py -f passwords.txt
```

### Interactive Prompt (Most Secure)
```powershell
python check_pwned.py -i
```
Prompts for passwords one at a time. Press Enter with no input to finish.

### JSON Output (for Integration)
```powershell
python check_pwned.py -f passwords.txt --json > results.json
```

### Web UI (Flask)
```powershell
python check_pwned.py --web
```
Open browser to `http://127.0.0.1:5000`

## Security Highlights

### K-Anonymity Implementation
- Only the first 5 characters of the SHA-1 hash are sent to the API
- The full password hash never leaves your computer
- Prevents the HIBP API from knowing which passwords you're checking

### Password Privacy in Output
- Passwords are never printed in output
- Only counts are shown (if breached, how many times)
- Safe for logging, scripts, and CI/CD pipelines

### Session Reuse
- Batch operations reuse a single HTTP session
- Reduces overhead and TCP/TLS handshakes
- Faster for checking many passwords

### Error Handling
- Network timeouts are handled gracefully
- API errors don't crash the tool
- Invalid input is rejected safely

## Performance Notes

- First check: ~500ms (API handshake)
- Subsequent checks: ~200-300ms each (session reused)
- Batch of 100 passwords: ~25-30 seconds

## Integration Examples

### PowerShell Script
```powershell
$passwords = @("pass1", "pass2", "pass3")
$json = python check_pwned.py @($passwords | ForEach-Object { "-p", $_ }) --json | ConvertFrom-Json
foreach ($result in $json) {
    if ($result.count -gt 0) {
        Write-Warning "Password $($result.index) has been breached $($result.count) times!"
    }
}
```

### Docker Integration (optional)
```dockerfile
FROM python:3.13-slim
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
ENTRYPOINT ["python", "check_pwned.py"]
```

## Installation & Setup

### Development Installation
```powershell
pip install -e .
check-pwned -p "test"
```

### Regular Installation
```powershell
pip install -r requirements.txt
python check_pwned.py --help
```

## Testing

Run unit tests:
```powershell
python -m pytest tests/ -v
```

The tests use mocked HTTP responses, so no actual API calls are made during testing.

## License & Attribution

- Built with Have I Been Pwned (https://haveibeenpwned.com/)
- Implements k-anonymity as described in the HIBP API documentation
- MIT License for this tool
