import random
import time

WORDS = [
    "python", "developer", "keyboard", "algorithm", "function",
    "variable", "terminal", "network", "database", "security",
    "interface", "software", "hardware", "compile", "syntax",
    "iteration", "recursion", "abstract", "boolean", "integer"
]

def play_typing_game():
    correct_count = 0
    total_attempts = 0
    combo = 0
    max_combo = 0

    print("--- Endless English Typing Game (Combo Edition) ---")
    print("Type the word and press Enter. Type 'exit' to quit.\n")

    while True:
        target = random.choice(WORDS)
        print(f"Word: {target}")
        
        start_time = time.time()
        user_input = input("> ").strip()
        elapsed = time.time() - start_time

        if user_input.lower() == "exit":
            acc = (correct_count / total_attempts * 100) if total_attempts > 0 else 0
            print("\n=== Game Over ===")
            print(f"Score: {correct_count}/{total_attempts} | Accuracy: {acc:.1f}% | Max Combo: {max_combo}")
            break

        total_attempts += 1

        if user_input == target:
            correct_count += 1
            combo += 1
            max_combo = max(max_combo, combo)
            wpm = round((len(target) / 5) / (elapsed / 60)) if elapsed > 0 else 0
            acc = (correct_count / total_attempts) * 100
            print(f"Correct! | Combo: {combo}x | Accuracy: {acc:.1f}% | Speed: {wpm} WPM\n")
        else:
            combo = 0
            acc = (correct_count / total_attempts) * 100
            print(f"Wrong! (Expected: '{target}') | Combo Reset! | Accuracy: {acc:.1f}%\n")

if __name__ == "__main__":
    play_typing_game()