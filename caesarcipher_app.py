# cipher_app.py
# ===========================================================================================
# A simple text encryption/decryption tool using a layered Caesar cipher + XOR algorithm.
# Pure Python + tkinter only — no external libraries required.
# ===========================================================================================
# Author  : MR.Mahdi

import tkinter as tk
from tkinter import messagebox
import base64


# ─────────────────────────────────────────────
# Encryption / Decryption Logic
# ─────────────────────────────────────────────

CAESAR_SHIFT = 3   # Number of positions to shift each character
XOR_KEY      = 42  # Byte value used for XOR masking


def caesar_encrypt(text: str, shift: int) -> str:
    """Shift every character's Unicode code point forward by `shift`."""
    return "".join(chr(ord(ch) + shift) for ch in text)


def caesar_decrypt(text: str, shift: int) -> str:
    """Reverse the Caesar shift by moving each code point back by `shift`."""
    return "".join(chr(ord(ch) - shift) for ch in text)


def xor_bytes(data: bytes, key: int) -> bytes:
    """XOR every byte in `data` with `key`. XOR is its own inverse."""
    return bytes(b ^ key for b in data)


def encrypt(plaintext: str) -> str:
    """
    Full encryption pipeline:
      1. Caesar-shift the text (+3).
      2. Encode the shifted text to UTF-8 bytes.
      3. XOR every byte with XOR_KEY (42).
      4. Base64-encode the result so the output is ASCII-safe.

    Returns a Base64 string that is safe to copy and paste anywhere.
    """
    if not plaintext:
        raise ValueError("Input message is empty.")

    shifted   = caesar_encrypt(plaintext, CAESAR_SHIFT)   # Step 1
    raw_bytes = shifted.encode("utf-8")                    # Step 2
    xor_ed    = xor_bytes(raw_bytes, XOR_KEY)             # Step 3
    encoded   = base64.b64encode(xor_ed).decode("ascii")  # Step 4
    return encoded


def decrypt(ciphertext: str) -> str:
    """
    Full decryption pipeline (exact reverse of encrypt):
    """
    if not ciphertext:
        raise ValueError("Input message is empty.")

    try:
        raw_bytes = base64.b64decode(ciphertext.encode("ascii"))  # Step 1
    except Exception:
        raise ValueError(
            "Invalid encrypted text.\n"
            "Make sure you pasted the complete encrypted output."
        )

    xor_ed   = xor_bytes(raw_bytes, XOR_KEY)              # Step 2

    try:
        shifted  = xor_ed.decode("utf-8")                 # Step 3
    except UnicodeDecodeError:
        raise ValueError(
            "Decryption failed: the data appears corrupted or was not\n"
            "encrypted with this tool."
        )

    plaintext = caesar_decrypt(shifted, CAESAR_SHIFT)     # Step 4
    return plaintext

# GUI Application :

class CipherApp:
    """Main application window: holds all widgets and event handlers."""

    # ── Colour / font palette ──────────────────────────────────────────
    BG          = "#1a1a2e"   # Dark navy background
    PANEL       = "#16213e"   # Slightly lighter panel
    ACCENT      = "#0f3460"   # Blue accent (frames / borders)
    GREEN       = "#00d4aa"   # Teal-green for Encrypt button
    RED         = "#e94560"   # Red-pink for Decrypt button
    NEUTRAL     = "#4a4e69"   # Neutral grey-blue for utility buttons
    TEXT_LIGHT  = "#edf2f4"   # Main text colour
    TEXT_MUTED  = "#8d99ae"   # Label / hint text colour
    FONT_LABEL  = ("Consolas", 10, "bold")
    FONT_TEXT   = ("Consolas", 11)
    FONT_BTN    = ("Consolas", 10, "bold")

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self._configure_root()
        self._build_ui()

    # ── Window setup ──────────────────────────────────────────────────

    def _configure_root(self) -> None:
        """Set window title, size, background, and prevent resize below minimum."""
        self.root.title("🔐  Cipher Tool — Caesar + XOR Encryption")
        self.root.configure(bg=self.BG)
        self.root.resizable(True, True)
        self.root.minsize(520, 520)

    # ── UI construction ───────────────────────────────────────────────

    def _build_ui(self) -> None:
        """Create and arrange every widget in the window."""
        pad = {"padx": 18, "pady": 6}

        # ── Header bar ────────────────────────────────────────────────
        header = tk.Frame(self.root, bg=self.ACCENT, pady=10)
        header.pack(fill="x")
        tk.Label(
            header,
            text="🔐  Cipher Tool",
            font=("Consolas", 16, "bold"),
            bg=self.ACCENT,
            fg=self.GREEN,
        ).pack()
        tk.Label(
            header,
            text="Caesar (+3)  ➜  XOR (key 42)  ➜  Base64",
            font=("Consolas", 9),
            bg=self.ACCENT,
            fg=self.TEXT_MUTED,
        ).pack()

        # ── Input section ────────────────────────────────────────────
        self._make_label("Input Message", **pad)
        self.input_text = self._make_textbox()

        # ── Action buttons row ───────────────────────────────────────
        btn_frame = tk.Frame(self.root, bg=self.BG)
        btn_frame.pack(**pad)

        self._btn(btn_frame, "🔒  Encrypt",       self.GREEN,   self._do_encrypt).pack(side="left", padx=5)
        self._btn(btn_frame, "🔓  Decrypt",       self.RED,     self._do_decrypt).pack(side="left", padx=5)
        self._btn(btn_frame, "📋  Paste to Input", self.NEUTRAL, self._paste_to_input).pack(side="left", padx=5)

        # ── Output section ───────────────────────────────────────────
        self._make_label("Output Message", **pad)
        self.output_text = self._make_textbox(readonly=True)

        # ── Copy output button ───────────────────────────────────────
        copy_frame = tk.Frame(self.root, bg=self.BG)
        copy_frame.pack(**pad)
        self._btn(copy_frame, "📄  Copy Output", self.NEUTRAL, self._copy_output).pack()

        # ── Status bar ───────────────────────────────────────────────
        self.status_var = tk.StringVar(value="Ready.")
        tk.Label(
            self.root,
            textvariable=self.status_var,
            font=("Consolas", 9),
            bg=self.ACCENT,
            fg=self.TEXT_MUTED,
            anchor="w",
            padx=10,
        ).pack(fill="x", side="bottom")

        # ── Bind right-click context menus ───────────────────────────
        self._bind_context_menu(self.input_text)
        self._bind_context_menu(self.output_text)

    def _make_label(self, text: str, **pack_kwargs) -> tk.Label:
        """Create and pack a styled section label."""
        lbl = tk.Label(
            self.root,
            text=text,
            font=self.FONT_LABEL,
            bg=self.BG,
            fg=self.TEXT_MUTED,
            anchor="w",
        )
        lbl.pack(fill="x", **pack_kwargs)
        return lbl

    def _make_textbox(self, readonly: bool = False) -> tk.Text:
        """
        Create a styled multi-line Text widget inside a bordered frame.
        `readonly` widgets block keyboard input but still allow selection/copy.
        """
        frame = tk.Frame(self.root, bg=self.GREEN, padx=1, pady=1)  # coloured border
        frame.pack(padx=18, pady=2, fill="x")

        widget = tk.Text(
            frame,
            height=5,
            width=50,
            font=self.FONT_TEXT,
            bg=self.PANEL,
            fg=self.TEXT_LIGHT,
            insertbackground=self.GREEN,   # cursor colour
            selectbackground=self.ACCENT,
            relief="flat",
            wrap="word",
            padx=8,
            pady=6,
        )
        widget.pack(fill="both", expand=True)

        if readonly:
            # Intercept every keystroke: allow Ctrl+A / Ctrl+C, block the rest.
            widget.bind("<Key>", self._block_typing)

        return widget

    @staticmethod
    def _block_typing(event: tk.Event) -> str:
        """
        Prevent typing into a 'read-only' text widget while still allowing
        keyboard shortcuts (Ctrl+A, Ctrl+C) and navigation keys.
        Returns "break" to suppress the default key-insertion behaviour.
        """
        allowed_keys = {
            "ctrl+a", "ctrl+c",           # select-all / copy shortcuts
            "Left", "Right", "Up", "Down",
            "Home", "End", "Prior", "Next",  # navigation
        }
        key = event.keysym
        ctrl = (event.state & 0x4) != 0   # True when Ctrl is held

        if ctrl and key.lower() in ("a", "c"):
            return None   # allow the shortcut to proceed normally
        if key in ("Left", "Right", "Up", "Down", "Home", "End", "Prior", "Next"):
            return None
        return "break"   # suppress everything else

    def _btn(self, parent: tk.Widget, label: str, colour: str, command) -> tk.Button:
        """Factory for styled buttons."""
        return tk.Button(
            parent,
            text=label,
            font=self.FONT_BTN,
            bg=colour,
            fg=self.BG,
            activebackground=self.TEXT_LIGHT,
            activeforeground=self.BG,
            relief="flat",
            cursor="hand2",
            padx=10,
            pady=5,
            command=command,
        )

    # ── Right-click context menu ──────────────────────────────────────

    def _bind_context_menu(self, widget: tk.Text) -> None:
        """
        Attach a right-click popup menu to `widget`.
        The menu has Copy, Cut, and Paste entries.
        We store the target widget in the menu so the callbacks know
        which widget to act on.
        """
        menu = tk.Menu(
            self.root,
            tearoff=0,
            bg=self.PANEL,
            fg=self.TEXT_LIGHT,
            activebackground=self.ACCENT,
            activeforeground=self.GREEN,
            font=self.FONT_TEXT,
            relief="flat",
        )

        # Each lambda captures `widget` and `menu` at definition time.
        menu.add_command(label="Copy",  command=lambda: self._ctx_copy(widget))
        menu.add_command(label="Cut",   command=lambda: self._ctx_cut(widget))
        menu.add_command(label="Paste", command=lambda: self._ctx_paste(widget))

        # Bind Button-3 (right-click) — works on Windows/Linux.
        # Also bind Button-2 for macOS (some mice send Button-2 for right-click).
        widget.bind("<Button-3>", lambda e: self._show_menu(e, menu))
        widget.bind("<Button-2>", lambda e: self._show_menu(e, menu))

    @staticmethod
    def _show_menu(event: tk.Event, menu: tk.Menu) -> None:
        """Display the context menu at the mouse cursor position."""
        try:
            menu.tk_popup(event.x_root, event.y_root)
        finally:
            menu.grab_release()

    # ── Context menu action callbacks ─────────────────────────────────

    def _ctx_copy(self, widget: tk.Text) -> None:
        """Copy selected text from `widget` to the system clipboard."""
        try:
            selected = widget.get(tk.SEL_FIRST, tk.SEL_LAST)
            self.root.clipboard_clear()
            self.root.clipboard_append(selected)
            self._set_status("Selection copied to clipboard.")
        except tk.TclError:
            self._set_status("Nothing selected to copy.")

    def _ctx_cut(self, widget: tk.Text) -> None:
        """Copy selected text then delete it from the widget."""
        try:
            selected = widget.get(tk.SEL_FIRST, tk.SEL_LAST)
            self.root.clipboard_clear()
            self.root.clipboard_append(selected)
            widget.delete(tk.SEL_FIRST, tk.SEL_LAST)
            self._set_status("Selection cut to clipboard.")
        except tk.TclError:
            self._set_status("Nothing selected to cut.")

    def _ctx_paste(self, widget: tk.Text) -> None:
        """Paste clipboard text into `widget` at the current insert position."""
        try:
            text = self.root.clipboard_get()
            widget.insert(tk.INSERT, text)
            self._set_status("Pasted from clipboard.")
        except tk.TclError:
            self._set_status("Clipboard is empty or contains non-text data.")

    # ── Button callbacks ──────────────────────────────────────────────

    def _do_encrypt(self) -> None:
        """Read input, encrypt it, write the ciphertext to the output box."""
        plaintext = self.input_text.get("1.0", tk.END).strip()
        try:
            result = encrypt(plaintext)
            self._set_output(result)
            self._set_status("✅  Encrypted successfully. Copy the output and send it.")
        except ValueError as err:
            messagebox.showerror("Encryption Error", str(err))
            self._set_status("❌  Encryption failed.")

    def _do_decrypt(self) -> None:
        """Read input, decrypt it, write the plaintext to the output box."""
        ciphertext = self.input_text.get("1.0", tk.END).strip()
        try:
            result = decrypt(ciphertext)
            self._set_output(result)
            self._set_status("✅  Decrypted successfully.")
        except ValueError as err:
            messagebox.showerror("Decryption Error", str(err))
            self._set_status("❌  Decryption failed — check the encrypted text.")

    def _copy_output(self) -> None:
        """Copy the entire output widget content to the system clipboard."""
        content = self.output_text.get("1.0", tk.END).strip()
        if not content:
            self._set_status("⚠️  Output is empty — nothing to copy.")
            return
        self.root.clipboard_clear()
        self.root.clipboard_append(content)
        self._set_status("📄  Output copied to clipboard.")

    def _paste_to_input(self) -> None:
        """Paste clipboard text into the input widget (clears existing content)."""
        try:
            text = self.root.clipboard_get()
        except tk.TclError:
            self._set_status("⚠️  Clipboard is empty or contains non-text data.")
            return
        self.input_text.delete("1.0", tk.END)
        self.input_text.insert("1.0", text)
        self._set_status("📋  Clipboard pasted into input.")

    # ── Helpers ───────────────────────────────────────────────────────

    def _set_output(self, text: str) -> None:
        """Replace the entire content of the output Text widget with `text`."""
        self.output_text.configure(state="normal")   # temporarily enable editing
        self.output_text.delete("1.0", tk.END)
        self.output_text.insert("1.0", text)
        self.output_text.configure(state="disabled") # lock it again
        # Note: we use state="disabled" here only when NOT using _block_typing
        # because _block_typing already intercepts keys; both approaches work.

    def _set_status(self, message: str) -> None:
        """Update the status bar text."""
        self.status_var.set(message)


# Entry point

def main() -> None:
    root = tk.Tk()
    app  = CipherApp(root)   # noqa: F841  (app kept alive via root.mainloop)
    root.mainloop()


if __name__ == "__main__":
    main()
