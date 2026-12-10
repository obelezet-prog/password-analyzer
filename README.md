# Password Strength Analyzer

A Python-based security tool that evaluates password strength using the `zxcvbn` algorithm.

## Features
- Scores passwords on a scale of 0 to 4 (Very Weak to Very Strong).
- Provides actionable feedback and warnings for weak passwords.
- Detects common dictionary words and patterns.
- Integrates the HaveIBeenPwned API to check for real-world data breaches.
- Utilizes k-anonymity (SHA-1 hashing) to ensure passwords are never sent over the network.
## How to Run
1. Clone this repository.
2. Install the required library:
   ```bash
   pip install zxcvbn