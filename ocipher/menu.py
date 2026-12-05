from .ciphers import *  # noqa: F401,F403
from . import ciphers as _ciphers
globals().update({k: v for k, v in vars(_ciphers).items() if not k.startswith("__")})

# ─── MAIN MENU ───────────────────────────────────────────────
CIPHERS = [
    ("Caesar Cipher",      cipher_caesar),
    ("ROT13",              cipher_rot13),
    ("Atbash Cipher",      cipher_atbash),
    ("Vigenere Cipher",    cipher_vigenere),
    ("Beaufort Cipher",    cipher_beaufort),
    ("Affine Cipher",      cipher_affine),
    ("Playfair Cipher",    cipher_playfair),
    ("Rail Fence Cipher",  cipher_rail_fence),
    ("Bacon's Cipher",     cipher_bacon),
    ("Polybius Square",    cipher_polybius),
    ("XOR Cipher",         cipher_xor),
    ("Brute Force Caesar", cipher_brute_force),
    ("Auto-Detect Cipher", cipher_auto_detect),
]

def _menu_item(num, name, clr=C.GREEN):
    return color(f"[{num:2}]", clr) + "  " + color(name, C.WHITE)

def main_menu():
    while True:
        clear()
        banner()

        left = CIPHERS[:7]
        right = CIPHERS[7:]
        name_w = max(len(n) for n, _ in CIPHERS)
        rows = max(len(left), len(right))
        for i in range(rows):
            lnum, lname = i + 1, left[i][0]
            left_s = "  " + color(f"[{lnum:2}]", C.GREEN) + "  " + color(lname.ljust(name_w), C.WHITE)
            if i < len(right):
                rnum, rname = i + 8, right[i][0]
                right_s = "   " + color(f"[{rnum:2}]", C.GREEN) + "  " + color(rname, C.WHITE)
            else:
                right_s = ""
            print(left_s + right_s)

        print()
        print(color("  [H]", C.YELLOW) + color("  Help", C.WHITE) +
              color("              ─ Usage guide", C.DIM))
        print(color("  [0]", C.RED) + color("  Exit", C.WHITE) +
              color("              ─ Quit OCipher", C.DIM))
        print()
        print(color("─" * 62, C.CYAN))

        choice = input(color("\n  [»] Select cipher: ", C.YELLOW)).strip().upper()

        if choice == "0":
            print(color("\n  [✔] Goodbye! — owlsec.org\n", C.GREEN))
            sys.exit(0)
        elif choice == "H":
            clear()
            banner()
            show_help()
            pause()
        else:
            try:
                idx = int(choice) - 1
                if 0 <= idx < len(CIPHERS):
                    clear()
                    CIPHERS[idx][1]()
                    pause()
                else:
                    print(color("  [✘] Invalid option.", C.RED))
                    pause()
            except ValueError:
                print(color("  [✘] Invalid option. Type H for help.", C.RED))
                pause()
