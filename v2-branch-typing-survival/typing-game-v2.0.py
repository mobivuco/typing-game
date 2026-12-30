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

RAW_WORDS = """
api app bit bug cpu css dev dns dom git gui hex ide int ip jar key lan log map net obj ram raw rom sql ssh ssl tcp udp url usb var vim web xml zip
byte code data disk file flag font grid hash host html http icon info init java json link list load lock loop menu mode node null path ping port root ruby rust save scan sync tags task test text tree type user view wifi zero
array async await block build bytes cache class click clone cloud codec const crash cyber debug email empty enter error event fetch field files float frame graph https index input layer linux local logic login macro macos media merge model mouse mysql nginx oauth panel parse patch pixel print proxy query queue react redis regex reset route scale scope shell shift slice solid stack stage state style super swift table token tuple unity users value video while world write yield
python syntax binary stream buffer client server memory socket packet router deploy commit branch header cookie module object method return system boolean integer compile network virtual cluster release version request payload session package library runtime inherit execute decimal pointer address operand default desktop digital display dynamic element feature gateway graphic hosting install keyword machine monitor offline openwrt openssl process program project scripts storage upgrade utility website windows
developer keyboard function variable terminal database security software hardware abstract protocol firewall conflict response instance debugger register operator argument password internet ethernet frontend backends compiler algorithm interface iteration recursion container exception condition statement parameter framework attribute encryption decryption
javascript typescript kubernetes middleware repository production deployment validation connection resolution throughput bandwidth powershell automation monitoring controller dependency inheritance polymorphism encapsulation asynchronous authentication authorization configuration documentation implementation infrastructure serialization virtualization microservices cryptography compatibility troubleshooting
act add age air art ask bad bag bar bed big bit box boy bus buy can car cat cup cut day dog dry ear eat egg end eye far fat few fly for fun get gym hat hot ice job joy key kid law leg let lie lip low man map may mix mom new now old one out pay pen pet pie pig put red run sad sea see set shy sit sky son sun tea ten top toy try use van war way wet win yes yet zoo
able area army away baby back ball band bank bear beat best bird blue boat body book born busy cake call calm camp card care city cold come cook cool dark date dear deep desk door down draw drop duck easy face fact fall farm fast feel film find fine fire fish food foot free from full game gift girl give glad gold good grow hair half hand hard head hear help high hill home hope hour idea jump keep kind king lake land last late leaf left life like line lion live long look love luck make many meal meat meet milk mind moon more most move much name near need news next nice night noon nose note open over page park part past plan play poor rain read real rest rice rich ride ring road rock room rose safe salt same sand save seat seed sell send ship shoe shop show side sign sing size slow snow soft song soup star stay step stop swim take talk tall team tell time town tree trip true turn very walk wall warm wash wear week well west wind wine wish wood word work year your
about above actor adult after again agree album alive alone along apple beach begin below birth black blood board brain bread break bring brown build chair cheap check child clean clear climb clock close cloud coach color count cover cream cross crowd dance drink drive early earth empty enjoy equal event every extra field final floor focus fresh front fruit funny glass grade grass great green group guess guest guide happy heart heavy hello hobby horse hotel house human hurry juice knife laugh learn leave lemon level light lucky lunch magic major march match maybe money month movie music never noise north novel nurse ocean offer often order other paint paper party peace phone photo piano piece pizza place plant plate point power price proud queen quick quiet radio ready relax right river round salad score sense seven shape share sharp sheep shirt short sight skill sleep small smart smile smoke snake sound south space speak speed spend sport stand start stone store story study sugar sunny sweet table taste teach thank thick thing think three tiger tired today tooth topic total touch train trash treat truck truth uncle under until usual valid value visit voice watch water wheel where which white whole woman world worry write wrong young youth
animal answer around arrive artist autumn banana basket beauty become before behind better bottle bottom branch bridge bright broken butter camera cancel candle carpet castle center chance change cheese choice choose church circle clever coffee common cookie corner couple course cousin create credit custom danger decide degree desert design dinner doctor dollar double dragon drawer driver during effect effort energy engine enough escape expect expert family famous father finger finish flight flower follow forest forget friend future garage garden gentle global golden ground growth guitar happen health heaven height honest hungry inside island jacket junior kitten leader lesson letter listen little lonely lovely market master matter member memory middle minute mirror mobile modern moment monkey mother museum nature nobody normal notice number office online orange parent people period person picnic planet player please plenty pocket police polite potato prefer pretty prince prison public purple rabbit reason record reduce repeat report result return reward rocket school screen search season second secret shadow shower silver simple singer single sister smooth soccer social spirit spring square street strong summer sunday sunset supply system talent target tennis ticket tomato tongue travel tunnel
"""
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

def render_lives(lives, max_lives=3):
    hearts = [f"{RED}♥{RESET}" if i < lives else f"{YELLOW}♡{RESET}" for i in range(max_lives)]
    return " ".join(hearts)


def play_typing_game():
    os.system("")
    words = load_words()

    max_lives = 3
    lives = max_lives
    correct_count = 0
    total_attempts = 0
    combo = 0
    max_combo = 0
    last_word = ""

    print(f"\n{BOLD}--- Endless English Typing Game (Survival Edition) ---{RESET}")
    print("3 Lives! Higher combo = longer words! Type 'exit' to quit.\n")

    while True:
        if combo < 3:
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

        print(f"Lives: {render_lives(lives, max_lives)} | Word ({len(target)} letters): {CYAN}{BOLD}{target}{RESET}")

        start_time = time.time()
        user_input = input("> ").strip()
        elapsed = time.time() - start_time

        if user_input.lower() == "exit":
            break

        total_attempts += 1
        if user_input == target:
            correct_count += 1
            combo += 1
            max_combo = max(max_combo, combo)
            wpm = round((len(target) / 5) / (elapsed / 60)) if elapsed > 0 else 0
            acc = (correct_count / total_attempts) * 100
            print(f"{GREEN}{BOLD}Correct!{RESET} | Combo: {YELLOW}{combo}x{RESET} | Accuracy: {acc:.1f}% | Speed: {CYAN}{wpm} WPM{RESET}\n")
        else:
            combo = 0
            lives -= 1
            acc = (correct_count / total_attempts) * 100
            diff_view = highlight_diff(target, user_input)
            print(f"{RED}{BOLD}Wrong!{RESET} Your input: {diff_view} (Expected: {GREEN}{target}{RESET}) | {RED}-1 Life!{RESET} | Accuracy: {acc:.1f}%\n")
            if lives <= 0:
                print(f"{RED}{BOLD}Out of lives! Game Over!{RESET}")
                break

    acc = (correct_count / total_attempts * 100) if total_attempts > 0 else 0
    print(f"\n{BOLD}=== Game Over ==={RESET}")
    print(f"Score: {GREEN}{correct_count}{RESET}/{total_attempts} | Accuracy: {CYAN}{acc:.1f}%{RESET} | Max Combo: {YELLOW}{max_combo}{RESET}")


if __name__ == "__main__":
    play_typing_game()
