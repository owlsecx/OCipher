<h1 align="center">🦉 OCipher</h1>

<p align="center"><b>Classical Cipher Tool</b><br/>
Caesar · Vigenère · Playfair · Affine · Rail Fence · Bacon · XOR · auto-detect</p>

<p align="center">
  <img src="https://img.shields.io/badge/Platform-Linux-0a0a0a?style=flat-square&labelColor=b30000" alt="Platform Linux"/>
  <img src="https://img.shields.io/badge/Category-OCipher-0a0a0a?style=flat-square&labelColor=b30000" alt="Category OCipher"/>
  <img src="https://img.shields.io/badge/License-GPL--3.0--only-0a0a0a?style=flat-square&labelColor=b30000" alt="License GPL-3.0-only"/>
  <img src="https://img.shields.io/badge/Python%203-0a0a0a?style=flat-square&labelColor=b30000" alt="Python 3"/>
  <img src="https://img.shields.io/badge/Deps-stdlib%20only-0a0a0a?style=flat-square&labelColor=b30000" alt="Deps stdlib only"/>
  <img src="https://img.shields.io/badge/OwlSec-Toolkit-0a0a0a?style=flat-square&labelColor=b30000" alt="OwlSec Toolkit"/>
  <img src="https://img.shields.io/badge/Version-2.0.0-0a0a0a?style=flat-square&labelColor=b30000" alt="Version 2.0.0"/>
</p>

<p align="center">
  <a href="https://github.com/owlsecx/OCipher/releases/tag/v2.0.0"><b>⬇️ Download v2.0.0</b></a> ·
  <a href="https://owlsec.org"><b>owlsec.org</b></a>
</p>

---

> ⚠️ **AUTHORISED USE ONLY** — For learning, authorised testing and puzzle work. Classical ciphers are not secure for real data.

---

## 📌 Overview

> 🔓 **OCipher is fully open source.** The complete source code is published in this
> repository under the GNU GPL-3.0. Nothing is hidden: read it, build it, audit it.

OCipher encrypts and decrypts text with classical algorithms: Caesar, ROT13,
Atbash, Vigenère, Beaufort, Affine, Playfair, Rail Fence, Bacon, Polybius and
XOR. It can brute-force all 26 Caesar shifts and score an unknown ciphertext
to suggest the likely cipher. Results can be exported as JSON or TXT, and
optionally appended to `ocipher_log.txt`. The tool is menu-driven; press **H**
in the menu for the usage guide.

---

## 💭 Why I built this

Classical ciphers come up in CTFs and in teaching, and I was tired of
switching between one-off scripts for Caesar, Vigenère and Playfair. I
wanted a single small menu that also tries to guess an unknown cipher and
can dump the result to a file. It is a learning tool — not a replacement
for modern cryptography (use OCrypt for that).

---

## ✨ Features

- Caesar, ROT13, Atbash, Vigenère, Beaufort and Affine
- Playfair, Rail Fence, Bacon and Polybius
- XOR with a key (encrypt = hex)
- Brute-force all 26 Caesar shifts
- Auto-detect likely cipher type
- **Scriptable auto-crack** — `--crack TEXT` ranks the likely cipher and prints the
  recovered plaintext (add `--json` for machine-readable output)
- Export each run as JSON or TXT; optional log file
- Interactive menu (press H for help)

---

## ⚙️ Requirements

- **Linux**
- Python 3.8+ (standard library only)

---

## 📥 Install / Download

**Prebuilt Linux x86-64 binary** — download `OCipher` from the
[v2.0.0 release](https://github.com/owlsecx/OCipher/releases/tag/v2.0.0):

```bash
chmod +x OCipher
./OCipher
```

**From source:**

```bash
git clone https://github.com/owlsecx/OCipher.git
cd OCipher
python3 -m ocipher
```

---

## 🚀 Usage

```bash
OCipher             # interactive menu
OCipher --version   # print version and exit
```

In the menu: choose a cipher by number, press **H** for the usage guide, or **0** to exit.
The tool is menu-driven; the only command-line flags are `--help` and `--version`.

---

## 🗂️ Project layout

```
LICENSE
README.md
pyproject.toml
.gitignore
OCipher.desktop
ocipher/__init__.py
ocipher/__main__.py
ocipher/app.py
ocipher/cipher_implementations.py
```

---

## 🔍 Transparency

OCipher is fully open source: the complete code is in this repository, so you can read
exactly what it does. **No telemetry, no analytics, no licence check-in.** Verify it
yourself — read the source.

Release signing, GPL compliance and vulnerability reporting:
[**TRUST.md**](https://github.com/owlsecx/owl-os/blob/main/TRUST.md)

---

## 🤝 Feedback and security

Report suspected vulnerabilities privately to **team@owlsec.org**. See the [security policy](https://github.com/owlsecx/owl-os/blob/main/SECURITY.md).

For non-security bugs and suggestions, [open an issue](https://github.com/owlsecx/OCipher/issues). Pull requests are welcome.

---

## 📦 Part of OwlSec Toolkit

This tool is part of the [OwlSec collection](https://github.com/owlsecx/owl-os#tools) of 313 open-source tools. [Owl OS 1.0 Security Core](https://owlsec.org) includes 275+ original tools and 100+ industry-standard tools.

🔗 [owlsec.org](https://owlsec.org)

---

## ©️ License

© 2026 Khaled.s.Haddad / Owlsec LLC

Released under the [GNU General Public License v3.0 only](LICENSE) (SPDX: `GPL-3.0-only`).
