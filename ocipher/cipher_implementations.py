from __future__ import annotations

import argparse
import string
import sys

from .app import C, banner, clear, color, english_score, export_result, get_mode, get_text, pause, print_header, print_result, show_help

def caesar(text, shift, mode):
    if mode == "D":
        shift = -shift
    result = []
    for ch in text:
        if ch.isalpha():
            base = ord("A") if ch.isupper() else ord("a")
            result.append(chr((ord(ch) - base + shift) % 26 + base))
        else:
            result.append(ch)
    return "".join(result)


def cipher_caesar():
    print_header("Caesar Cipher")
    mode = get_mode()
    if not mode:
        return
    text = get_text()
    if not text:
        return
    try:
        shift = int(input(color("  [»] Shift (1-25): ", C.YELLOW)).strip())
        shift = shift % 26
    except ValueError:
        print(color("  [✘] Invalid shift.", C.RED))
        return
    if shift == 0:
        print(color("  [!] Shift 0 leaves text unchanged.", C.YELLOW))
    result = caesar(text, shift, mode)
    print_result("Caesar", mode, text, result, f"shift={shift}")
    export_result({"cipher": "Caesar", "mode": mode, "shift": shift,
                   "input": text, "output": result})


def rot13(text):
    return caesar(text, 13, "E")


def cipher_rot13():
    print_header("ROT13 Cipher")
    print(color("  ROT13 is symmetric — apply twice to reverse.", C.DIM))
    text = get_text()
    if not text:
        return
    result = rot13(text)
    print_result("ROT13", "E/D", text, result)
    export_result({"cipher": "ROT13", "input": text, "output": result})


def atbash(text):
    result = []
    for ch in text:
        if ch.isalpha():
            base = ord("A") if ch.isupper() else ord("a")
            result.append(chr(base + 25 - (ord(ch) - base)))
        else:
            result.append(ch)
    return "".join(result)


def cipher_atbash():
    print_header("Atbash Cipher")
    print(color("  Atbash is symmetric — same function encrypts and decrypts.", C.DIM))
    text = get_text()
    if not text:
        return
    result = atbash(text)
    print_result("Atbash", "E/D", text, result)
    export_result({"cipher": "Atbash", "input": text, "output": result})


def vigenere(text, key, mode):
    key = "".join(c for c in key.upper() if c.isalpha())
    if not key:
        return text
    result = []
    ki = 0
    for ch in text:
        if ch.isalpha():
            shift = ord(key[ki % len(key)]) - ord("A")
            if mode == "D":
                shift = -shift
            base = ord("A") if ch.isupper() else ord("a")
            result.append(chr((ord(ch) - base + shift) % 26 + base))
            ki += 1
        else:
            result.append(ch)
    return "".join(result)


def cipher_vigenere():
    print_header("Vigenere Cipher")
    mode = get_mode()
    if not mode:
        return
    text = get_text()
    if not text:
        return
    key = input(color("  [»] Key (letters only): ", C.YELLOW)).strip()
    if not key:
        return
    letters = "".join(c for c in key if c.isalpha())
    if not letters:
        print(color("  [✘] Key must contain at least one letter.", C.RED))
        return
    result = vigenere(text, key, mode)
    print_result("Vigenere", mode, text, result, letters)
    export_result({"cipher": "Vigenere", "mode": mode, "key": letters,
                   "input": text, "output": result})


def beaufort(text, key):
    key = "".join(c for c in key.upper() if c.isalpha())
    if not key:
        return text
    result = []
    ki = 0
    for ch in text:
        if ch.isalpha():
            shift = ord(key[ki % len(key)]) - ord("A")
            base = ord("A") if ch.isupper() else ord("a")
            result.append(chr((shift - (ord(ch) - base)) % 26 + base))
            ki += 1
        else:
            result.append(ch)
    return "".join(result)


def cipher_beaufort():
    print_header("Beaufort Cipher")
    print(color("  Beaufort is symmetric — same key encrypts and decrypts.", C.DIM))
    text = get_text()
    if not text:
        return
    key = input(color("  [»] Key: ", C.YELLOW)).strip()
    if not key:
        return
    letters = "".join(c for c in key if c.isalpha())
    if not letters:
        print(color("  [✘] Key must contain at least one letter.", C.RED))
        return
    result = beaufort(text, key)
    print_result("Beaufort", "E/D", text, result, letters)
    export_result({"cipher": "Beaufort", "key": letters, "input": text, "output": result})


AFFINE_VALID_A = [1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25]


def mod_inverse(a, m=26):
    for x in range(1, m):
        if (a * x) % m == 1:
            return x
    return None


def affine(text, a, b, mode):
    if a not in AFFINE_VALID_A:
        return None
    result = []
    a_inv = mod_inverse(a)
    for ch in text:
        if ch.isalpha():
            base = ord("A") if ch.isupper() else ord("a")
            x = ord(ch) - base
            if mode == "E":
                y = (a * x + b) % 26
            else:
                if a_inv is None:
                    return None
                y = (a_inv * (x - b)) % 26
            result.append(chr(y + base))
        else:
            result.append(ch)
    return "".join(result)


def cipher_affine():
    print_header("Affine Cipher")
    print(color(f"  Valid 'a' values: {AFFINE_VALID_A}", C.DIM))
    mode = get_mode()
    if not mode:
        return
    text = get_text()
    if not text:
        return
    try:
        a = int(input(color("  [»] Key a (must be coprime with 26): ", C.YELLOW)).strip())
        b = int(input(color("  [»] Key b (0-25): ", C.YELLOW)).strip())
    except ValueError:
        print(color("  [✘] Invalid keys.", C.RED))
        return
    result = affine(text, a, b, mode)
    if result is None:
        print(color(f"  [✘] 'a'={a} is not valid. Choose from: {AFFINE_VALID_A}", C.RED))
        return
    print_result("Affine", mode, text, result, f"a={a}, b={b}")
    export_result({"cipher": "Affine", "mode": mode, "a": a, "b": b,
                   "input": text, "output": result})


def build_playfair_matrix(key):
    key = "".join(c for c in key.upper() if c.isalpha()).replace("J", "I")
    seen = []
    for ch in key + string.ascii_uppercase:
        if ch == "J":
            continue
        if ch.isalpha() and ch not in seen:
            seen.append(ch)
    return [seen[i * 5:(i + 1) * 5] for i in range(5)]


def find_pos(matrix, ch):
    ch = ch.upper().replace("J", "I")
    for r in range(5):
        for c in range(5):
            if matrix[r][c] == ch:
                return r, c
    return None, None


def playfair_prep(text):
    text = "".join(c for c in text.upper().replace("J", "I") if c.isalpha())
    result = []
    i = 0
    while i < len(text):
        a = text[i]
        if i + 1 < len(text):
            b = text[i + 1]
            if a == b:
                result.append(a + "X")
                i += 1
            else:
                result.append(a + b)
                i += 2
        else:
            result.append(a + "X")
            i += 1
    return result


def playfair(text, key, mode):
    matrix = build_playfair_matrix(key)
    pairs = playfair_prep(text)
    d = 1 if mode == "E" else -1
    result = []
    for pair in pairs:
        r1, c1 = find_pos(matrix, pair[0])
        r2, c2 = find_pos(matrix, pair[1])
        if r1 is None or r2 is None:
            continue
        if r1 == r2:
            result.append(matrix[r1][(c1 + d) % 5] + matrix[r2][(c2 + d) % 5])
        elif c1 == c2:
            result.append(matrix[(r1 + d) % 5][c1] + matrix[(r2 + d) % 5][c2])
        else:
            result.append(matrix[r1][c2] + matrix[r2][c1])
    return "".join(result)


def cipher_playfair():
    print_header("Playfair Cipher")
    print(color("  Letters only. J→I. Odd pairs and doubles padded with X.", C.DIM))
    mode = get_mode()
    if not mode:
        return
    text = get_text()
    if not text:
        return
    key = input(color("  [»] Key: ", C.YELLOW)).strip()
    if not key:
        return
    letters = "".join(c for c in key if c.isalpha())
    if not letters:
        print(color("  [✘] Key must contain at least one letter.", C.RED))
        return
    result = playfair(text, key, mode)
    note = "Decrypt may include X fillers (HELXLO… for HELLO)." if mode == "D" else ""
    print_result("Playfair", mode, text, result, letters, note=note)
    export_result({"cipher": "Playfair", "mode": mode, "key": letters,
                   "input": text, "output": result})


def rail_fence_encrypt(text, rails):
    fence = [[] for _ in range(rails)]
    rail, direction = 0, 1
    for ch in text:
        fence[rail].append(ch)
        if rail == 0:
            direction = 1
        elif rail == rails - 1:
            direction = -1
        rail += direction
    return "".join("".join(r) for r in fence)


def rail_fence_decrypt(text, rails):
    n = len(text)
    rail, direction = 0, 1
    pattern = []
    for _ in range(n):
        pattern.append(rail)
        if rail == 0:
            direction = 1
        elif rail == rails - 1:
            direction = -1
        rail += direction
    lengths = [pattern.count(r) for r in range(rails)]
    starts = [sum(lengths[:r]) for r in range(rails)]
    fence = [list(text[starts[r]:starts[r] + lengths[r]]) for r in range(rails)]
    result = []
    ptrs = [0] * rails
    for r in pattern:
        result.append(fence[r][ptrs[r]])
        ptrs[r] += 1
    return "".join(result)


def cipher_rail_fence():
    print_header("Rail Fence Cipher")
    mode = get_mode()
    if not mode:
        return
    text = get_text()
    if not text:
        return
    try:
        rails = int(input(color("  [»] Number of rails (2-10): ", C.YELLOW)).strip())
        if rails < 2 or rails > 10:
            raise ValueError
    except ValueError:
        print(color("  [✘] Invalid rails.", C.RED))
        return
    result = rail_fence_encrypt(text, rails) if mode == "E" else rail_fence_decrypt(text, rails)
    print_result("Rail Fence", mode, text, result, f"rails={rails}")
    export_result({"cipher": "Rail Fence", "mode": mode, "rails": rails,
                   "input": text, "output": result})


BACON_MAP = {
    "A": "AAAAA", "B": "AAAAB", "C": "AAABA", "D": "AAABB", "E": "AABAA",
    "F": "AABAB", "G": "AABBA", "H": "AABBB", "I": "ABAAA", "J": "ABAAA",
    "K": "ABAAB", "L": "ABABA", "M": "ABABB", "N": "ABBAA", "O": "ABBAB",
    "P": "ABBBA", "Q": "ABBBB", "R": "BAAAA", "S": "BAAAB", "T": "BAABA",
    "U": "BAABB", "V": "BAABB", "W": "BABAA", "X": "BABAB", "Y": "BABBA", "Z": "BABBB",
}


BACON_REV = {}


for _k, _v in BACON_MAP.items():
    BACON_REV.setdefault(_v, _k)


def bacon_encrypt(text):
    result = []
    for ch in text.upper():
        if ch in BACON_MAP:
            result.append(BACON_MAP[ch])
        elif ch == " ":
            continue
    return " ".join(result)


def bacon_decrypt(text):
    result = []
    for group in text.split():
        group = group.upper()
        result.append(BACON_REV.get(group, "?"))
    return "".join(result)


def cipher_bacon():
    print_header("Bacon's Cipher")
    print(color("  I/J and U/V share codes (standard 24-letter Bacon).", C.DIM))
    mode = get_mode()
    if not mode:
        return
    text = get_text()
    if not text:
        return
    result = bacon_encrypt(text) if mode == "E" else bacon_decrypt(text)
    print_result("Bacon", mode, text, result)
    export_result({"cipher": "Bacon", "mode": mode, "input": text, "output": result})


POLYBIUS_GRID = [
    ["A", "B", "C", "D", "E"],
    ["F", "G", "H", "I", "K"],
    ["L", "M", "N", "O", "P"],
    ["Q", "R", "S", "T", "U"],
    ["V", "W", "X", "Y", "Z"],
]


def polybius_encrypt(text):
    result = []
    for ch in text.upper():
        if ch == "J":
            ch = "I"
        found = False
        for r in range(5):
            for c in range(5):
                if POLYBIUS_GRID[r][c] == ch:
                    result.append(f"{r + 1}{c + 1}")
                    found = True
                    break
            if found:
                break
    return " ".join(result)


def polybius_decrypt(text):
    tokens = text.split()
    result = []
    for token in tokens:
        token = token.strip()
        if len(token) == 2 and token.isdigit():
            r, c = int(token[0]) - 1, int(token[1]) - 1
            if 0 <= r < 5 and 0 <= c < 5:
                result.append(POLYBIUS_GRID[r][c])
            else:
                result.append("?")
    return "".join(result)


def cipher_polybius():
    print_header("Polybius Square Cipher")
    print(color("  J is merged with I. Output is row-column pairs (1-5).", C.DIM))
    mode = get_mode()
    if not mode:
        return
    text = get_text()
    if not text:
        return
    result = polybius_encrypt(text) if mode == "E" else polybius_decrypt(text)
    print_result("Polybius", mode, text, result)
    export_result({"cipher": "Polybius", "mode": mode, "input": text, "output": result})


def xor_bytes(data: bytes, key: bytes) -> bytes:
    return bytes(b ^ key[i % len(key)] for i, b in enumerate(data))


def _looks_hex(s: str) -> bool:
    s = s.replace(" ", "").replace("0x", "")
    return len(s) >= 2 and len(s) % 2 == 0 and all(c in "0123456789abcdefABCDEF" for c in s)


def cipher_xor():
    print_header("XOR Cipher")
    print(color("  Encrypt outputs hex. Decrypt accepts hex (or raw text).", C.DIM))
    mode = get_mode()
    if not mode:
        return
    text = get_text()
    if not text:
        return
    key = input(color("  [»] Key (any string): ", C.YELLOW)).strip()
    if not key:
        return
    kb = key.encode("utf-8")
    if mode == "E":
        out = xor_bytes(text.encode("utf-8"), kb)
        result = out.hex()
        extra = key + "  (output = hex)"
    else:
        raw = bytes.fromhex(text.replace(" ", "").replace("0x", "")) if _looks_hex(text) \
            else text.encode("utf-8")
        out = xor_bytes(raw, kb)
        result = out.decode("utf-8", errors="replace")
        extra = key + "  (input parsed as hex)" if _looks_hex(text) else key
    print_result("XOR", mode, text, result, extra)
    export_result({"cipher": "XOR", "mode": mode, "key": key,
                   "input": text, "output": result})


def cipher_brute_force():
    print_header("Brute Force — Caesar All Shifts")
    text = get_text()
    if not text:
        return
    print()
    print(color(f"  {'SHIFT':<8} {'RESULT'}", C.DIM))
    print(color("─" * 62, C.CYAN))
    scored = []
    for shift in range(26):
        res = caesar(text, shift, "D")
        sc = english_score(res)
        scored.append((shift, res, sc))
    best_shift = max(range(26), key=lambda i: scored[i][2])
    results = []
    for shift, res, sc in scored:
        results.append({"shift": shift, "result": res, "score": round(sc, 2)})
        marker = color("  ◀ likely", C.GREEN) if shift == best_shift else ""
        print(f"  {color(str(shift) + ':', C.CYAN)}  {color(res, C.WHITE)}{marker}")
    print()
    print(color(f"  Best English score: shift {best_shift} → {scored[best_shift][1]}", C.GREEN))
    export_result({"cipher": "Caesar Brute Force", "input": text,
                   "best_shift": best_shift, "all_shifts": results})


def auto_detect(text):
    clues = []
    tokens = [t for t in text.upper().split() if t]
    orig_score = english_score(text)

    if tokens and all(len(t) == 5 and set(t) <= {"A", "B"} for t in tokens):
        clues.append(("Bacon", "HIGH", bacon_decrypt(text)))

    if tokens and all(len(t) == 2 and t.isdigit() and all(c in "12345" for c in t) for t in tokens):
        clues.append(("Polybius", "HIGH", polybius_decrypt(text)))

    rot = rot13(text)
    rot_score = english_score(rot)
    if rot_score > orig_score + 4 and rot_score >= 12:
        clues.append(("ROT13", "HIGH", rot))
    elif rot_score > orig_score + 1:
        clues.append(("ROT13", "MEDIUM", rot))

    atb = atbash(text)
    atb_score = english_score(atb)
    if atb_score > orig_score + 4 and atb_score >= 12:
        clues.append(("Atbash", "HIGH", atb))
    elif atb_score > orig_score + 1:
        clues.append(("Atbash", "LOW", atb))

    if _looks_hex(text) or any(ord(c) > 127 for c in text):
        clues.append(("XOR", "MEDIUM", "Looks like hex or binary — try XOR decrypt"))

    best_shift, best_res, best_sc = 0, text, orig_score
    for shift in range(1, 26):
        cand = caesar(text, shift, "D")
        sc = english_score(cand)
        if sc > best_sc:
            best_shift, best_res, best_sc = shift, cand, sc
    if best_shift and best_sc > orig_score + 3:
        clues.append(("Caesar", "MEDIUM", f"shift {best_shift}: {best_res}"))
    else:
        clues.append(("Caesar", "LOW", "Try brute force — 26 shifts"))

    structured = {c[0] for c in clues if c[1] == "HIGH" and c[0] in ("Bacon", "Polybius")}
    if structured:
        clues = [c for c in clues if c[0] in structured or c[0] == "XOR"]
    clues.sort(key=lambda x: {"HIGH": 0, "MEDIUM": 1, "LOW": 2}.get(x[1], 3))
    return clues


def cipher_auto_detect():
    print_header("Auto-Detect Cipher Type")
    text = get_text()
    if not text:
        return
    print()
    clues = auto_detect(text)
    print(color("  Detection Results:", C.CYAN + C.BOLD))
    print(color("─" * 62, C.CYAN))
    for cipher, confidence, hint in clues:
        conf_clr = C.GREEN if confidence == "HIGH" else \
                   C.YELLOW if confidence == "MEDIUM" else C.DIM
        print("  " + color(f"[{confidence}]", conf_clr) + "  " +
              color(cipher + ":", C.CYAN) + "  " +
              color(str(hint)[:48], C.WHITE))
    print()
    print(color("  Tip: try HIGH matches first. Plain English should not", C.DIM))
    print(color("  rank ROT13/Atbash as HIGH.", C.DIM))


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


def cli_crack(text: str, as_json: bool) -> int:
    """Scriptable auto-crack: rank likely classical ciphers for TEXT."""
    clues = auto_detect(text)
    if as_json:
        import json as _json
        print(_json.dumps({
            "input": text,
            "candidates": [{"cipher": n, "confidence": c, "result": r} for n, c, r in clues],
        }, indent=2, ensure_ascii=False))
        return 0 if clues else 1
    print(color(f"  OCipher — auto-crack  ({len(clues)} candidate(s))", C.CYAN + C.BOLD))
    if not clues:
        print(color("  [!] No candidate decryption found.", C.YELLOW))
        return 1
    for name, conf, res in clues:
        print(f"  [{conf:<6}] {color(name, C.GREEN)}: {res}")
    return 0


def main() -> None:
    parser = argparse.ArgumentParser(prog="OCipher", description="OCipher — Classical Cipher Tool (owlsec.org)")
    parser.add_argument("--version", action="version", version="OCipher 2.0.0")
    parser.add_argument("--crack", metavar="TEXT", help="Auto-detect & break a classical cipher (scriptable)")
    parser.add_argument("--json", action="store_true", help="With --crack: emit JSON")
    args = parser.parse_args()
    if args.crack is not None:
        sys.exit(cli_crack(args.crack, args.json))
    try:
        main_menu()
    except EOFError:
        print(color("\n\n  [✔] Goodbye! — owlsec.org\n", C.GREEN))
    except KeyboardInterrupt:
        print(color("\n\n  [!] Interrupted by user. Exiting...\n", C.YELLOW))
        sys.exit(0)
    except Exception as e:
        print(color(f"\n  [✘] Error: {e}", C.RED))
        sys.exit(1)
