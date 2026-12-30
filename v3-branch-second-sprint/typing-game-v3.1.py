import os
import random
import sys
import time

def supports_color():
    if "idlelib" in sys.modules:
        return False
    if os.name == "nt":
        os.system("")
    return hasattr(sys.stdout, "isatty") and sys.stdout.isatty()


USE_COLOR = supports_color()
GREEN = "\033[92m" if USE_COLOR else ""
RED = "\033[91m" if USE_COLOR else ""
YELLOW = "\033[93m" if USE_COLOR else ""
CYAN = "\033[96m" if USE_COLOR else ""
BOLD = "\033[1m" if USE_COLOR else ""
RESET = "\033[0m" if USE_COLOR else ""

RAW_WORDS = [
    "api", "app", "bit", "bug", "cpu", "css", "dev", "dns", "dom", "git",
    "gui", "hex", "ide", "int", "ip", "jar", "key", "lan", "log", "map",
    "net", "obj", "ram", "raw", "rom", "sql", "ssh", "ssl", "tcp", "udp",
    "url", "usb", "var", "vim", "web", "xml", "zip",
    "byte", "code", "data", "disk", "file", "flag", "font", "grid", "hash",
    "host", "html", "http", "icon", "info", "init", "java", "json", "link",
    "list", "load", "lock", "loop", "menu", "mode", "node", "null", "path",
    "ping", "port", "root", "ruby", "rust", "save", "scan", "sync", "tags",
    "task", "test", "text", "tree", "type", "user", "view", "wifi", "zero",

    "array", "async", "await", "block", "build", "bytes", "cache", "class",
    "click", "clone", "cloud", "codec", "const", "crash", "cyber", "debug",
    "email", "empty", "enter", "error", "event", "fetch", "field", "files",
    "float", "frame", "graph", "https", "index", "input", "layer", "linux",
    "local", "logic", "login", "macro", "macos", "media", "merge", "model",
    "mouse", "mysql", "nginx", "oauth", "panel", "parse", "patch", "pixel",
    "print", "proxy", "query", "queue", "react", "redis", "regex", "reset",
    "route", "scale", "scope", "shell", "shift", "slice", "solid", "stack",
    "stage", "state", "style", "super", "swift", "table", "token", "tuple",
    "unity", "users", "value", "video", "while", "world", "write", "yield",
    "python", "syntax", "binary", "stream", "buffer", "client", "server",
    "memory", "socket", "packet", "router", "deploy", "commit", "branch",
    "header", "cookie", "module", "object", "method", "return", "system",

    "boolean", "integer", "compile", "network", "virtual", "cluster",
    "release", "version", "request", "payload", "session", "package",
    "library", "runtime", "inherit", "execute", "decimal", "pointer",
    "address", "operand", "default", "desktop", "digital", "display",
    "dynamic", "element", "feature", "gateway", "graphic", "hosting",
    "install", "keyword", "machine", "monitor", "offline", "openwrt",
    "openssl", "process", "program", "project", "scripts", "storage",
    "upgrade", "utility", "website", "windows",
    "developer", "keyboard", "function", "variable", "terminal",
    "database", "security", "software", "hardware", "abstract",
    "protocol", "firewall", "conflict", "response", "instance",
    "debugger", "register", "operator", "argument", "password",
    "internet", "ethernet", "frontend", "backends", "compiler",

    "algorithm", "interface", "iteration", "recursion", "container",
    "exception", "condition", "statement", "parameter", "framework",
    "attribute", "encryption", "decryption", "javascript", "typescript",
    "kubernetes", "middleware", "repository", "production", "deployment",
    "validation", "connection", "resolution", "throughput", "bandwidth",
    "powershell", "automation", "monitoring", "controller", "dependency",
    "inheritance", "polymorphism", "encapsulation", "asynchronous",
    "authentication", "authorization", "configuration", "documentation",
    "implementation", "infrastructure", "serialization", "virtualization",
    "microservices", "cryptography", "compatibility", "troubleshooting"
]
DEFAULT_WORDS = sorted(list({w.strip().lower() for w in RAW_WORDS.split() if w.strip().isalpha()}))


def load_words(filename="words.txt"):
    if os.path.exists(filename):
        with open(filename, "r", encoding="utf-8") as f:
            content = f.read().replace(",", " ")
        words = [w.strip().lower() for w in content.split() if w.strip().isalpha()]
        if words:
            print(f"{CYAN}[Loaded {len(words)} words from {filename}]{RESET}")
            return words
    print(f"{YELLOW}[{filename} not found, using built-in {len(DEFAULT_WORDS)} words]{RESET}")
    return DEFAULT_WORDS


def highlight_diff(target, user_input):
    result = []
    max_len = max(len(target), len(user_input))
    for i in range(max_len):
        if i < len(user_input) and i < len(target):
            if user_input[i] == target[i]:
                result.append(f"{GREEN}{user_input[i]}{RESET}")
            else:
                result.append(f"{RED}{BOLD}{user_input[i]}{RESET}")
        elif i < len(user_input):
            result.append(f"{RED}{BOLD}{user_input[i]}{RESET}")
        else:
            result.append(f"{RED}_{RESET}")
    return "".join(result)


def get_time_limit(word):
    return round(3.0 + len(word) * 0.45, 1)


def play_typing_game():
    os.system("")
    words = load_words()
    correct_count = 0
    total_attempts = 0
    combo = 0
    max_combo = 0
    last_word = ""
    fever_left = 0

    print(f"{BOLD}--- SecondSprint (Timed & Fever Edition) ---{RESET}")
    print("Beat the timer! 15x Combo triggers FEVER MODE (5 short words)! Type 'exit' to quit.\n")

    while True:
        if fever_left > 0:
            pool = [w for w in words if len(w) <= 4]
        elif combo < 3:
            pool = [w for w in words if len(w) <= 4]
        elif combo < 6:
            pool = [w for w in words if 5 <= len(w) <= 6]
        elif combo < 10:
            pool = [w for w in words if 7 <= len(w) <= 8]
        else:
            pool = [w for w in words if len(w) >= 9]

        active_pool = pool if pool else words
        target = random.choice(active_pool)
        if len(active_pool) > 1:
            while target == last_word:
                target = random.choice(active_pool)
        last_word = target

        time_limit = get_time_limit(target)
        fever_tag = f"{YELLOW}{BOLD}[ FEVER x{fever_left}]{RESET} " if fever_left > 0 else ""
        print(f"{fever_tag}Limit: {YELLOW}{time_limit}s{RESET} | Word ({len(target)} letters): {CYAN}{BOLD}{target}{RESET}")

        start_time = time.time()
        user_input = input("> ").strip()
        elapsed = time.time() - start_time

        if user_input.lower() == "exit":
            acc = (correct_count / total_attempts * 100) if total_attempts > 0 else 0
            print(f"\n{BOLD}=== Game Over ==={RESET}")
            print(f"Score: {GREEN}{correct_count}{RESET}/{total_attempts} | Accuracy: {CYAN}{acc:.1f}%{RESET} | Max Combo: {YELLOW}{max_combo}{RESET}")
            break

        total_attempts += 1

        if elapsed > time_limit:
            combo = 0
            fever_left = 0
            acc = (correct_count / total_attempts) * 100
            print(f"{RED}{BOLD} Time's up!{RESET} ({elapsed:.1f}s > {time_limit}s) | Combo Reset! | Accuracy: {acc:.1f}%\n")
        elif user_input == target:
            correct_count += 1
            combo += 1
            max_combo = max(max_combo, combo)
            wpm = round((len(target) / 5) / (elapsed / 60)) if elapsed > 0 else 0
            acc = (correct_count / total_attempts) * 100

            if fever_left > 0:
                fever_left -= 1

            fever_msg = ""
            if combo % 15 == 0:
                fever_left = 5
                fever_msg = f" | {YELLOW}{BOLD} FEVER MODE ACTIVATED! (Next 5 words are short!){RESET}"

            print(f"{GREEN}{BOLD}Correct!{RESET} ({elapsed:.1f}s) | Combo: {YELLOW}{combo}x{RESET} | Accuracy: {acc:.1f}% | Speed: {CYAN}{wpm} WPM{RESET}{fever_msg}\n")
        else:
            combo = 0
            fever_left = 0
            acc = (correct_count / total_attempts) * 100
            diff_view = highlight_diff(target, user_input)
            print(f"{RED}{BOLD}Wrong!{RESET} Your input: {diff_view} (Expected: {GREEN}{target}{RESET}) | Combo Reset! | Accuracy: {acc:.1f}%\n")

if __name__ == "__main__":
    play_typing_game()