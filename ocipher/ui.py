# ============================================================
#                 OCipher - Classical Cipher Tool
#   Caesar | Vigenere | ROT13 | Atbash | Playfair | Rail Fence
#   Beaufort | Affine | Bacon | Polybius | XOR | Auto-Detect
#
#   Author  : khaled.s.haddad
#   Website : owlsec.org
#   Version : 2.0
# ============================================================

from __future__ import annotations

import os
import sys
import json
import string
from datetime import datetime

# ─── COLORS ──────────────────────────────────────────────────
class C:
    RED     = "\033[91m"
    GREEN   = "\033[92m"
    YELLOW  = "\033[93m"
    CYAN    = "\033[96m"
    WHITE   = "\033[97m"
    BOLD    = "\033[1m"
    RESET   = "\033[0m"
    MAGENTA = "\033[95m"
    BLUE    = "\033[94m"
    DIM     = "\033[2m"
    ORANGE  = "\033[38;5;214m"

def color(text, clr):
    return f"{clr}{text}{C.RESET}"

HELP_INNER = 60

def _box_line(inner: str, border_clr, text_clr) -> None:
    text = inner[:HELP_INNER].ljust(HELP_INNER)
    print(color("║", border_clr) + color(text, text_clr) + color("║", border_clr))

# ─── BANNER ──────────────────────────────────────────────────
def banner():
    print(color(r"""
   ██████╗  ██████╗██╗██████╗ ██╗  ██╗███████╗██████╗
  ██╔═══██╗██╔════╝██║██╔══██╗██║  ██║██╔════╝██╔══██╗
  ██║   ██║██║     ██║██████╔╝███████║█████╗  ██████╔╝
  ██║   ██║██║     ██║██╔═══╝ ██╔══██║██╔══╝  ██╔══██╗
  ╚██████╔╝╚██████╗██║██║     ██║  ██║███████╗██║  ██║
   ╚═════╝  ╚═════╝╚═╝╚═╝     ╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝
""", C.CYAN))
    print(color("          Classical Cipher Tool  v2.0", C.MAGENTA))
    print(color("  Caesar|Vigenere|Playfair|Affine|Rail|Bacon|XOR", C.WHITE))
    print()
    print(color("  Author  : ", C.DIM + C.WHITE) + color("khaled.s.haddad", C.CYAN) +
          color("   |   Website : ", C.DIM + C.WHITE) + color("owlsec.org", C.CYAN))
    print(color("─" * 62, C.CYAN))
    print()

# ─── HELP ────────────────────────────────────────────────────
def show_help():
    print()
    print(color("╔" + "═" * HELP_INNER + "╗", C.CYAN))
    _box_line("OCipher — Help & Usage".center(HELP_INNER), C.CYAN, C.BOLD + C.WHITE)
    print(color("╠" + "═" * HELP_INNER + "╣", C.CYAN))
    sections = [
        ("DESCRIPTION", [
            "OCipher encrypts and decrypts text using classical",
            "cipher algorithms. Includes brute-force Caesar and",
            "auto-detect for unknown ciphertext.",
        ]),
        ("CIPHERS", [
            "[1]  Caesar       — Shift letters by N positions",
            "[2]  ROT13        — Caesar with fixed shift of 13",
            "[3]  Atbash       — Reverse alphabet substitution",
            "[4]  Vigenere     — Polyalphabetic key-based cipher",
            "[5]  Beaufort     — Reciprocal Vigenere variant",
            "[6]  Affine       — a*x+b mod 26 (a coprime to 26)",
            "[7]  Playfair     — Digraph substitution (J→I, X pad)",
            "[8]  Rail Fence   — Zigzag transposition cipher",
            "[9]  Bacon        — 5-bit A/B substitution",
            "[10] Polybius     — 5x5 grid coordinate cipher",
            "[11] XOR          — XOR with key (encrypt = hex)",
            "[12] Brute Force  — Try all 26 Caesar shifts",
            "[13] Auto-Detect  — Score likely cipher type",
        ]),
        ("OUTPUT", [
            "Export results as JSON or TXT after each run.",
            "Optional append to ocipher_log.txt.",
        ]),
        ("DISCLAIMER", [
            "Classical ciphers are NOT secure for real data.",
            "Use OCrypt for modern encryption.",
        ]),
    ]
    for title, lines in sections:
        _box_line("  ┌─ " + title, C.CYAN, C.YELLOW)
        for line in lines:
            _box_line("  │  " + line, C.CYAN, C.WHITE)
        _box_line("", C.CYAN, C.WHITE)
    print(color("╚" + "═" * HELP_INNER + "╝", C.CYAN))
    print()

# ─── HELPERS ─────────────────────────────────────────────────
def clear():
    os.system("cls" if os.name == "nt" else "clear")

def pause():
    input(color("\n  [↩] Press Enter to return to main menu...", C.YELLOW))

def print_header(title):
    print()
    print(color("─" * 62, C.CYAN))
    print(color("  " + title, C.BOLD + C.CYAN))
    print(color("─" * 62, C.CYAN))

def get_stamp():
    return datetime.now().strftime("%Y%m%d_%H%M%S")

def get_mode():
    print(color("\n  [E] Encrypt   [D] Decrypt", C.WHITE))
    m = input(color("  [»] Mode: ", C.YELLOW)).strip().upper()
    return m if m in ("E", "D") else None

def get_text():
    t = input(color("  [»] Enter text: ", C.CYAN)).strip()
    return t if t else None

def print_result(cipher_name, mode, original, result, extra="", note=""):
    mode_label = {"E": "Encrypt", "D": "Decrypt", "E/D": "Encrypt/Decrypt"}.get(mode, mode)
    print()
    print(color("─" * 62, C.CYAN))
    print(f"  {color('Cipher    :', C.CYAN)} {color(cipher_name, C.WHITE)}")
    print(f"  {color('Mode      :', C.CYAN)} {color(mode_label, C.WHITE)}")
    if extra:
        print(f"  {color('Key       :', C.CYAN)} {color(str(extra), C.WHITE)}")
    print(f"  {color('Input     :', C.CYAN)} {color(original, C.YELLOW)}")
    print(f"  {color('Output    :', C.CYAN)} {color(result, C.GREEN + C.BOLD)}")
    if note:
        print(f"  {color('Note      :', C.DIM)} {color(note, C.DIM)}")
    print(color("─" * 62, C.CYAN))

def export_result(data, prefix="ocipher"):
    print()
    choice = input(color("  [?] Export? [J]SON / [T]XT / [L]og / [N]o: ", C.YELLOW)).strip().upper()
    stamp = get_stamp()
    if choice == "J":
        fname = f"{prefix}_{stamp}.json"
        with open(fname, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        print(color(f"  [✔] JSON saved: {fname}", C.GREEN))
    elif choice == "T":
        fname = f"{prefix}_{stamp}.txt"
        with open(fname, "w", encoding="utf-8") as f:
            for k, v in data.items():
                f.write(f"{k}: {v}\n")
        print(color(f"  [✔] TXT saved: {fname}", C.GREEN))
    elif choice == "L":
        with open("ocipher_log.txt", "a", encoding="utf-8") as f:
            stamp2 = datetime.now().strftime("[%Y-%m-%d %H:%M:%S]")
            f.write(f"{stamp2}\n")
            for k, v in data.items():
                f.write(f"{k}: {v}\n")
            f.write("─" * 60 + "\n\n")
        print(color("  [✔] Logged to ocipher_log.txt", C.GREEN))

def english_score(text: str) -> float:
    if not text:
        return 0.0
    s = text.upper()
    freq = "ETAOINSHRDLCUMWFGYPBVKJXQZ"
    score = 0.0
    letters = 0
    for ch in s:
        if ch in freq:
            score += (26 - freq.index(ch))
            letters += 1
        elif ch == " ":
            score += 12
    return score / max(letters, 1)

