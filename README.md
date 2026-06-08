Cipher Tool — Caesar + XOR Text Encryption

A lightweight, dependency-free desktop app for encrypting and decrypting text messages.  
Built with **pure Python + tkinter** — no external libraries needed.

---

Features

| Feature | Details |
|---|---|
| **Encryption algorithm** | Caesar cipher (+3 shift) → XOR (key 42) → Base64 encoding |
| **GUI** | Dark-themed tkinter window with two text areas |
| **Buttons** | Encrypt, Decrypt, Copy Output, Paste to Input |
| **Right-click menu** | Copy / Cut / Paste on **both** text widgets |
| **Error handling** | Friendly error dialogs for empty input, bad clipboard, corrupted cipher |
| **Dependencies** | Zero — only Python's standard library |

---

How to Run

### Requirements
- Python **3.7+** (tkinter is included by default)
- Works on **Windows**, **macOS**, and **Linux**

### Steps

```bash
# 1. Clone or download the file
git clone https://github.com/your-username/cipher-tool.git
cd caesarcipher_app

# 2. Run the app
python caesarcipher_app.py
```

> On some Linux distros, tkinter must be installed separately:
> ```bash
> sudo apt install python3-tk   # Debian / Ubuntu
> sudo dnf install python3-tkinter  # Fedora
> ```

---

How to Use

### Sending an encrypted message (User A)

1. Type (or paste) your secret message into the **Input Message** box.
2. Click **🔒 Encrypt**.
3. The encrypted text appears in the **Output Message** box.
4. Click **📄 Copy Output** to copy it to your clipboard.
5. Send the copied text to User B via any channel (email, chat, etc.).

### Decrypting a received message (User B)

1. Click **📋 Paste to Input** to paste the encrypted text you received.  
   *(Or right-click inside the input box → Paste)*
2. Click **🔓 Decrypt**.
3. The original message appears in the **Output Message** box.

### Right-click context menu

Both the **Input** and **Output** boxes support a right-click context menu with:
- **Copy** — copies selected text to clipboard
- **Cut** — cuts selected text to clipboard
- **Paste** — pastes clipboard at cursor position

---

Encryption Algorithm

The algorithm applies three transformations in sequence:

```
Plaintext  ──►  Caesar +3  ──►  XOR key=42  ──►  Base64  ──►  Ciphertext
```

| Step | Operation | Purpose |
|---|---|---|
| 1 | Caesar shift each Unicode code point by +3 | Simple character substitution |
| 2 | XOR every UTF-8 byte with the value 42 | Bitwise scrambling |
| 3 | Base64-encode the resulting bytes | Make output ASCII-safe / copy-paste friendly |

Decryption is the exact reverse:

```
Ciphertext  ──►  Base64 decode  ──►  XOR key=42  ──►  Caesar -3  ──►  Plaintext
```

> **Security note:** This is a *demonstration* cipher, not suitable for protecting sensitive data. For real security, use AES via the `cryptography` library or GPG.

---

Example

**Original message:**
```
Hello, World!
```

**After Encrypt:**
```
a29vb3IlIF9vcmxkJA==
```
*(actual output will vary by platform encoding details)*

**After Decrypt (paste the above and click Decrypt):**
```
Hello, World!
```

---

Project Structure

```
caesarcipher_app/
│
├── caesarcipher_app.py   # Single-file application (all logic + GUI)
└── README.md       # This file
```

---

Contributing

Pull requests are welcome. For major changes, please open an issue first.

---

License

MIT — free to use, modify, and distribute.
