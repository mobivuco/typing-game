import os
import random
import time

DEFAULT_WORDS = [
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

def load_words(filename="words.txt"):
    if os.path.exists(filename):
        with open(filename, "r", encoding="utf-8") as f:
            content = f.read().replace(",", " ")
            words = [w.strip() for w in content.split() if w.strip().isalpha()]
        if words:
            print(f"[Loaded {len(words)} words from {filename}]")
            return words
    print(f"[{filename} not found, using built-in {len(DEFAULT_WORDS)} words]")
    return DEFAULT_WORDS

def play_typing_game():
    words = load_words()
    correct_count = 0
    total_attempts = 0
    combo = 0
    max_combo = 0

    print("--- Endless English Typing Game (Combo Difficulty Edition) ---")
    print("Higher combo = longer words! Type 'exit' to quit.\n")

    while True:
        if combo < 3:
            pool = [w for w in words if len(w) <= 4]
        elif combo < 6:
            pool = [w for w in words if 5 <= len(w) <= 6]
        elif combo < 10:
            pool = [w for w in words if 7 <= len(w) <= 8]
        else:
            pool = [w for w in words if len(w) >= 9]

        target = random.choice(pool if pool else words)
        print(f"Word ({len(target)} letters): {target}")
        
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
