import hashlib
import requests
from zxcvbn import zxcvbn

def check_password_strength(password):
    results = zxcvbn(password)
    score = results['score']
    score_labels = {
        0: "Too Guessable (Very Weak)",
        1: "Very Guessable (Weak)",
        2: "Somewhat Guessable (Moderate)",
        3: "Safely Unguessable (Strong)",
        4: "Very UnGuessable (Very Strong)"
    }
    
    print(f"\n--- Strength Analysis ---")
    print(f"Score: {score}/4 - {score_labels[score]}")
    
    feedback = results['feedback']
    if feedback['warning']:
        print(f"Warning: {feedback['warning']}")
    if feedback['suggestions']:
        print(f"Suggestions: {', '.join(feedback['suggestions'])}")

def check_pwned_password(password):
    # 1. Hash the password using SHA-1
    sha1_password = hashlib.sha1(password.encode('utf-8')).hexdigest().upper()
    
    # 2. Split the hash into the first 5 chars (prefix) and the rest (suffix)
    prefix = sha1_password[:5]
    suffix = sha1_password[5:]
    
    # 3. Query the HIBP API using k-anonymity (only sending the 5-char prefix)
    url = f"https://api.pwnedpasswords.com/range/{prefix}"
    headers = {"User-Agent": "Password-Strength-Analyzer"}
    response = requests.get(url, headers=headers)
    
    # 4. Check if our suffix is in the list returned by the API
    if response.status_code == 200:
        hashes = (line.split(':') for line in response.text.splitlines())
        for h, count in hashes:
            if h == suffix:
                return int(count)
    return 0

# --- Main Program ---
if __name__ == "__main__":
    user_password = input("Enter a password to analyze: ")
    
    # Run the strength check
    check_password_strength(user_password)
    
    # Run the breach check
    print(f"\n--- Breach Analysis ---")
    print("Checking HaveIBeenPwned database (using k-anonymity)...")
    breach_count = check_pwned_password(user_password)
    
    if breach_count > 0:
        print(f"⚠️ DANGER: This password has been found in {breach_count:,} data breaches!")
        print("You should never use this password.")
    else:
        print("✅ GOOD: This password was not found in any known data breaches.")