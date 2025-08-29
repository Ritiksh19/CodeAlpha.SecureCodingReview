
# Secure Coding Review – Task 3 (Detailed)

## Insecure Implementation Issues
- SQL Injection
- Plaintext password storage
- No input validation
- Weak error handling

## Secure Implementation Fixes
- Parameterized queries
- Strong password hashing (PBKDF2-HMAC with salt)
- Input validation
- Safe error handling

## Recommendations
- Use bcrypt/argon2 if available
- Add account lockouts for brute force
- Apply least privilege to DB
- Enable monitoring & logging
