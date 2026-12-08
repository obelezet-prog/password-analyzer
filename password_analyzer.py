from zxcvbn import zxcvbn

def check_password_strength(password):
    # Run the zxcvbn analysis
    results = zxcvbn(password)
    
    # Extract the score (0 to 4)
    score = results['score']
    
    # Map the score to a text label
    score_labels = {
        0: "Too Guessable (Very Weak)",
        1: "Very Guessable (Weak)",
        2: "Somewhat Guessable (Moderate)",
        3: "Safely Unguessable (Strong)",
        4: "Very UnGuessable (Very Strong)"
    }
    
    # Print the results
    print(f"\nPassword analyzed: {password}")
    print(f"Score: {score}/4 - {score_labels[score]}")
    
    # Check for warnings and suggestions
    feedback = results['feedback']
    if feedback['warning']:
        print(f"Warning: {feedback['warning']}")
    if feedback['suggestions']:
        print(f"Suggestions: {', '.join(feedback['suggestions'])}")

# --- Let's test it! ---
# We will ask the user (you) to type a password
user_password = input("Enter a password to test: ")
check_password_strength(user_password)