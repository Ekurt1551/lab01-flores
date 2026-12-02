
import os
import sys
import time
import random
import string

# ==========================================
#       CYBERPUNK 2077 TERMINAL
# ==========================================

os.system("")

RESET = "\033[0m"
BOLD = "\033[1m"
CYAN = "\033[96m"
PINK = "\033[95m"
PURPLE = "\033[35m"
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
WHITE = "\033[97m"
BLUE = "\033[94m"

username = "NIGHT_RUNNER"
credits = 2500
level = 12
xp = 450

# ==========================================
#             UTILITIES
# ==========================================

def clear():
    os.system("cls" if os.name == "nt" else "clear")


def line():
    print(CYAN + "═" * 60 + RESET)


def typing(text, delay=0.015, color=CYAN):
    print(color, end="")
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print(RESET)


def loading(message="INITIALIZING SYSTEM"):
    print(f"\n{PINK}[ {message} ]{RESET}")

    for i in range(31):
        bar = "█" * i + "░" * (30-i)
        percent = int(i / 30 * 100)
        print(
            f"\r{CYAN}[{bar}] {percent}%{RESET}",
            end="", flush=True
        )
        time.sleep(0.025)

    print(f"\n{GREEN}ACCESS GRANTED.{RESET}\n")


def glitch():
    symbols = "01#@$%&*"
    for _ in range(5):
        print(
            PINK + "".join(
                random.choice(symbols) for _ in range(55)
            ) + RESET
        )
        time.sleep(0.07)


# ==========================================
#                LOGO
# ==========================================

def banner():
    clear()

    print(PINK + BOLD + r"""
 ██████╗██╗   ██╗██████╗ ███████╗██████╗
██╔════╝╚██╗ ██╔╝██╔══██╗██╔════╝██╔══██╗
██║      ╚████╔╝ ██████╔╝█████╗  ██████╔╝
██║       ╚██╔╝  ██╔══██╗██╔═══╝  ██╔══██╗
╚██████╗   ██║   ██████╔╝███████╗██║  ██║
 ╚═════╝   ╚═╝   ╚═════╝ ╚══════╝╚═╝  ╚═╝

       N E O   T O K Y O   2 0 7 7
""" + RESET)

    line()
    print(CYAN + BOLD +
          "          NEURAL CYBER SYSTEM v4.0" + RESET)
    line()


# ==========================================
#            MATRIX RAIN
# ==========================================

def matrix_rain():
    clear()
    print(GREEN + BOLD + "ENTERING THE MATRIX...\n" + RESET)

    for _ in range(15):
        row = "".join(
            random.choice("01ABCDEFGHIJKLMNOPQRSTUVWXYZ")
            for _ in range(65)
        )
        print(GREEN + row + RESET)
        time.sleep(0.07)

    input("\nPress ENTER to return...")


# ==========================================
#             DASHBOARD
# ==========================================

def dashboard():
    clear()
    banner()

    print(PINK + BOLD + """
  ╔══════════════════════════════════════════════════╗
  ║              PLAYER CONTROL CENTER              ║
  ╠══════════════════════════════════════════════════╣
""" + RESET)

    print(f"  {CYAN}USERNAME  : {WHITE}{username}")
    print(f"  {CYAN}LEVEL     : {YELLOW}{level}")
    print(f"  {CYAN}XP        : {GREEN}{xp}/1000")
    print(f"  {CYAN}CREDITS   : {YELLOW}€{credits}")
    print(f"  {CYAN}LOCATION  : {PINK}NEO TOKYO - SECTOR 09")
    print(f"  {CYAN}NETWORK   : {GREEN}CONNECTED")
    print(f"  {CYAN}FIREWALL  : {GREEN}ACTIVE")
    print(f"  {CYAN}AI CORE   : {PURPLE}OPERATIONAL")

    print(PINK + """
  ╚══════════════════════════════════════════════════╝
""" + RESET)


# ==========================================
#             NETWORK SCANNER
# ==========================================

def network_scan():
    clear()
    banner()

    typing("Connecting to network nodes...")
    loading("SCANNING NETWORK")

    nodes = [
        "NEO TOKYO SERVER",
        "NIGHT CITY DATABASE",
        "CYBERNET MAINFRAME",
        "QUANTUM NODE 09",
        "NEURAL NETWORK"
    ]

    for node in nodes:
        status = random.choice(["ONLINE", "ONLINE", "SECURED"])
        print(
            f"{CYAN}[ NODE DETECTED ] {WHITE}{node}"
            f" {GREEN}[{status}]{RESET}"
        )
        time.sleep(0.3)

    print(f"\n{GREEN}SCAN COMPLETE. 5 NODES DISCOVERED.{RESET}")
    input("\nPress ENTER to continue...")


# ==========================================
#           PASSWORD GENERATOR
# ==========================================

def password_generator():
    clear()
    banner()

    print(PINK + "         QUANTUM PASSWORD GENERATOR" + RESET)

    try:
        length = int(input("\nPassword length (8-40): "))

        if length < 8 or length > 40:
            print(RED + "Choose a length between 8 and 40." + RESET)
        else:
            characters = string.ascii_letters + string.digits + "!@#$%"
            password = "".join(
                random.choice(characters) for _ in range(length)
            )

            print(f"\n{GREEN}GENERATED PASSWORD:{RESET}")
            print(CYAN + BOLD + password + RESET)

    except ValueError:
        print(RED + "Invalid input." + RESET)

    input("\nPress ENTER to continue...")


# ==========================================
#            HACKING SIMULATOR
# ==========================================

def hacking_simulator():
    clear()
    banner()

    typing("WELCOME TO THE CYBER TRAINING SIMULATOR...")
    print(PINK + "\nMISSION: DECRYPT THE ACCESS CODE" + RESET)

    secret = random.randint(100, 999)
    attempts = 5

    while attempts > 0:
        try:
            guess = int(input(
                f"\n{CYAN}ENTER 3-DIGIT CODE > {RESET}"
            ))

            if guess == secret:
                print(GREEN + "\nACCESS GRANTED!" + RESET)
                print(YELLOW + "MISSION COMPLETE! +250 XP" + RESET)
                return

            elif guess < secret:
                print(YELLOW + "CODE TOO LOW." + RESET)

            else:
                print(RED + "CODE TOO HIGH." + RESET)

            attempts -= 1
            print(f"ATTEMPTS REMAINING: {attempts}")

        except ValueError:
            print(RED + "NUMBERS ONLY!" + RESET)

    print(RED + f"\nMISSION FAILED. CODE: {secret}" + RESET)
    input("\nPress ENTER to continue...")


# ==========================================
#              CITY EXPLORER
# ==========================================

def city_explorer():
    clear()
    banner()

    locations = [
        "NEON STREET",
        "UNDERGROUND MARKET",
        "CYBER DISTRICT",
        "NIGHT CITY TOWER",
        "ABANDONED LABORATORY"
    ]

    print(PINK + "       SELECT YOUR DESTINATION" + RESET)

    for i, location in enumerate(locations, 1):
        print(f"{CYAN}[{i}] {WHITE}{location}")

    try:
        choice = int(input("\nSelect location > "))

        if 1 <= choice <= len(locations):
            print(
                f"\n{GREEN}TRAVELING TO "
                f"{locations[choice-1]}...{RESET}"
            )
            loading("CITY NAVIGATION")
            typing("WELCOME, RUNNER.")
        else:
            print(RED + "Invalid destination." + RESET)

    except ValueError:
        print(RED + "Invalid input." + RESET)

    input("\nPress ENTER to continue...")


# ==========================================
#             SYSTEM STATUS
# ==========================================

def system_status():
    clear()
    banner()

    print(PINK + "          SYSTEM DIAGNOSTICS" + RESET)

    stats = [
        ("CPU", random.randint(20, 85)),
        ("RAM", random.randint(30, 90)),
        ("NETWORK", random.randint(60, 99)),
        ("AI CORE", random.randint(70, 99))
    ]

    for name, value in stats:
        bars = "█" * (value // 5)
        empty = "░" * (20 - value // 5)

        print(f"\n{CYAN}{name:10}{RESET}")
        print(f"{GREEN}[{bars}{empty}] {value}%{RESET}")

    print(f"\n{GREEN}ALL SYSTEMS OPERATIONAL.{RESET}")
    input("\nPress ENTER to continue...")


# ==========================================
#               MAIN MENU
# ==========================================

def main_menu():

    while True:
        dashboard()

        print(PINK + BOLD + """
  ╔════════════════════ MAIN MENU ═══════════════════╗
  ║                                                  ║
  ║  [1]  SYSTEM DIAGNOSTICS                         ║
  ║  [2]  NETWORK SCANNER                            ║
  ║  [3]  PASSWORD GENERATOR                         ║
  ║  [4]  HACKING TRAINING SIMULATOR                 ║
  ║  [5]  ENTER THE MATRIX                           ║
  ║  [6]  EXPLORE NIGHT CITY                         ║
  ║  [7]  GLITCH EFFECT                              ║
  ║  [8]  SHUTDOWN SYSTEM                            ║
  ║                                                  ║
  ╚══════════════════════════════════════════════════╝
""" + RESET)

        choice = input(
            f"\n{CYAN}root@neocity:~$ {RESET}"
        ).strip()

        if choice == "1":
            system_status()

        elif choice == "2":
            network_scan()

        elif choice == "3":
            password_generator()

        elif choice == "4":
            hacking_simulator()

        elif choice == "5":
            matrix_rain()

        elif choice == "6":
            city_explorer()

        elif choice == "7":
            clear()
            glitch()
            input("\nPress ENTER to continue...")

        elif choice == "8":
            clear()
            glitch()
            typing("DISCONNECTING FROM NEURAL NETWORK...")
            loading("SHUTTING DOWN")
            print(PINK + BOLD +
                  "GOODBYE, NIGHT RUNNER." + RESET)
            break

        else:
            print(RED + "\nUNKNOWN COMMAND!" + RESET)
            time.sleep(1)


# ==========================================
#              START PROGRAM
# ==========================================

if __name__ == "__main__":
    banner()
    typing("BOOTING NEURAL CYBER SYSTEM...")
    loading("CONNECTING TO NEO TOKYO")
    typing("WELCOME BACK, NIGHT RUNNER.", 0.04, PINK)
    time.sleep(1)
    main_menu()
