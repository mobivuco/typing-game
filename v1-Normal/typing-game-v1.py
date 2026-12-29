import random
import time

WORDS = [
    "python", "developer", "keyboard", "algorithm", "function",
    "variable", "terminal", "network", "database", "security",
    "interface", "software", "hardware", "compile", "syntax",
    "iteration", "recursion", "abstract", "boolean", "integer"
]

def play_typing_game():
    score = 0
    print("--- Endless English Typing Game ---")
    print("Type the word shown and press Enter. Type 'exit' to quit\n")

    while True:
        target = random.choice(WORDS)
        print(f"Word: {target}")
        
        start_time = time.time()
        user_input = input("> ").strip()
        elapsed = time.time() - start_time

        if user_input.lower() == "exit":
            print(f"\nGame Over! Final Score: {score}")
            break

        if user_input == target:
            score += 1
            wpm = round((len(target) / 5) / (elapsed / 60)) if elapsed > 0 else 0
            print(f"Correct! | Score: {score} | Speed: {wpm} WPM\n")
        else:
            print(f"Wrong! The word was '{target}'. Try the next one!\n")

if __name__ == "__main__":
    play_typing_game()
