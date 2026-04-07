import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import threading
import time
import json
import logging
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from core.browser import create_driver
from core.monitor import is_slot_available
from core.form_filler import fill_form
from notifications.notifier import notify
import config

# ── Theme Colors ─────────────────────────────────────────────
BG_DARK   = "#0f0f1a"
BG_CARD   = "#1a1a2e"
BG_INPUT  = "#16213e"
ACCENT    = "#e94560"
GREEN     = "#00d4aa"
YELLOW    = "#ffd460"
GRAY      = "#555577"
WHITE     = "#eaeaea"
TEXT_DIM  = "#8888aa"


class QVCMonitor(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("QVC Slot Monitor — Qatar Visa Center")
        self.geometry("560x750")
        self.resizable(False, False)
        self.configure(bg=BG_DARK)
        self.protocol("WM_DELETE_WINDOW", self._on_close)

        self.running   = False
        self.driver    = None
        self.checks    = 0
        self.thread    = None

        self._setup_styles()
        self._build_ui()
        self._load_users()

    # ── Styles ───────────────────────────────────────────────
    def _setup_styles(self):
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure("TEntry",
                        fieldbackground=BG_INPUT,
                        foreground=WHITE,
                        insertcolor=WHITE,
                        bordercolor=GRAY,
                        lightcolor=BG_INPUT,
                        darkcolor=BG_INPUT)
        style.configure("TCombobox",
                        fieldbackground=BG_INPUT,
                        foreground=WHITE,
                        background=BG_INPUT)

    # ── UI Builder ───────────────────────────────────────────
    def _build_ui(self):
        # Header
        header = tk.Frame(self, bg=BG_CARD, height=80)
        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(header, text="🛂  QVC Slot Monitor",
                 font=("Segoe UI", 20, "bold"),
                 bg=BG_CARD, fg=WHITE).pack(side="left", padx=25, pady=10)

        self.status_badge = tk.Label(header, text="  STOPPED  ",
                                     font=("Segoe UI", 9, "bold"),
                                     bg=GRAY, fg=WHITE, padx=8, pady=4)
        self.status_badge.pack(side="right", padx=20, pady=25)

        # Subtitle
        tk.Label(self, text="Pakistan — Automated Appointment Booking System",
                 font=("Segoe UI", 9), bg=BG_DARK, fg=TEXT_DIM).pack(pady=(8, 0))

        # ── User Details Card ─────────────────────────────────
        self._section_label("👤  Applicant Details")
        card1 = tk.Frame(self, bg=BG_CARD, bd=0)
        card1.pack(fill="x", padx=20, pady=(4, 12))

        self.v_passport = tk.StringVar()
        self.v_visa     = tk.StringVar()
        self.v_phone    = tk.StringVar()
        self.v_email    = tk.StringVar()
        self.v_name     = tk.StringVar()

        self._field(card1, "Full Name",    self.v_name)
        self._field(card1, "Passport No",  self.v_passport)
        self._field(card1, "Visa No",      self.v_visa)
        self._field(card1, "Phone",        self.v_phone)
        self._field(card1, "Email",        self.v_email)

        # ── Settings Card ─────────────────────────────────────
        self._section_label("⚙️  Settings")
        card2 = tk.Frame(self, bg=BG_CARD, bd=0)
        card2.pack(fill="x", padx=20, pady=(4, 12))

        self.v_interval = tk.StringVar(value="20")
        self._field(card2, "Check Interval (sec)", self.v_interval)

        # Notification toggles
        tog_row = tk.Frame(card2, bg=BG_CARD)
        tog_row.pack(fill="x", padx=15, pady=(4, 10))
        tk.Label(tog_row, text="Notifications", width=18, anchor="w",
                 font=("Segoe UI", 9), bg=BG_CARD, fg=TEXT_DIM).pack(side="left")

        self.v_email_on    = tk.BooleanVar(value=True)
        self.v_sms_on      = tk.BooleanVar(value=True)
        self.v_call_on     = tk.BooleanVar(value=True)
        self.v_whatsapp_on = tk.BooleanVar(value=False)

        for text, var in [("Email", self.v_email_on), ("SMS", self.v_sms_on),
                          ("Call", self.v_call_on), ("WhatsApp", self.v_whatsapp_on)]:
            tk.Checkbutton(tog_row, text=text, variable=var,
                           bg=BG_CARD, fg=WHITE, selectcolor=BG_INPUT,
                           activebackground=BG_CARD, activeforeground=WHITE,
                           font=("Segoe UI", 9)).pack(side="left", padx=6)

        # ── Stats Row ─────────────────────────────────────────
        stats = tk.Frame(self, bg=BG_DARK)
        stats.pack(fill="x", padx=20, pady=(0, 8))

        self.lbl_checks   = self._stat(stats, "Total Checks", "0")
        self.lbl_last     = self._stat(stats, "Last Check", "—")
        self.lbl_uptime   = self._stat(stats, "Status", "Idle")

        # ── Buttons ───────────────────────────────────────────
        btn_frame = tk.Frame(self, bg=BG_DARK)
        btn_frame.pack(pady=8)

        self.btn_start = tk.Button(btn_frame, text="▶   START MONITORING",
                                   font=("Segoe UI", 11, "bold"),
                                   bg=GREEN, fg="#000000", relief="flat",
                                   padx=20, pady=10, cursor="hand2",
                                   command=self._start)
        self.btn_start.pack(side="left", padx=8)

        self.btn_stop = tk.Button(btn_frame, text="■   STOP",
                                  font=("Segoe UI", 11, "bold"),
                                  bg=ACCENT, fg=WHITE, relief="flat",
                                  padx=20, pady=10, cursor="hand2",
                                  state="disabled", command=self._stop)
        self.btn_stop.pack(side="left", padx=8)

        # ── Log ───────────────────────────────────────────────
        self._section_label("📋  Activity Log")
        self.log = scrolledtext.ScrolledText(
            self, height=10, font=("Consolas", 9),
            bg="#0a0a14", fg="#aaaacc",
            insertbackground=WHITE, relief="flat",
            bd=0, state="disabled", wrap="word"
        )
        self.log.pack(fill="both", padx=20, pady=(2, 10))
        self.log.tag_config("green",  foreground=GREEN)
        self.log.tag_config("red",    foreground=ACCENT)
        self.log.tag_config("yellow", foreground=YELLOW)
        self.log.tag_config("gray",   foreground=TEXT_DIM)

        # Footer
        tk.Label(self, text="Slot milne pe: Email • SMS • Call • WhatsApp • Auto Form Fill",
                 font=("Segoe UI", 8), bg=BG_DARK, fg=GRAY).pack(pady=(0, 8))

    def _section_label(self, text):
        tk.Label(self, text=text, font=("Segoe UI", 10, "bold"),
                 bg=BG_DARK, fg=WHITE).pack(anchor="w", padx=22, pady=(10, 2))

    def _field(self, parent, label, var):
        row = tk.Frame(parent, bg=BG_CARD)
        row.pack(fill="x", padx=15, pady=3)
        tk.Label(row, text=label, width=20, anchor="w",
                 font=("Segoe UI", 9), bg=BG_CARD, fg=TEXT_DIM).pack(side="left")
        e = tk.Entry(row, textvariable=var, font=("Segoe UI", 10),
                     bg=BG_INPUT, fg=WHITE, insertbackground=WHITE,
                     relief="flat", bd=6, highlightthickness=1,
                     highlightcolor=ACCENT, highlightbackground=GRAY)
        e.pack(side="left", fill="x", expand=True, ipady=4)

    def _stat(self, parent, label, value):
        frame = tk.Frame(parent, bg=BG_CARD, padx=12, pady=8)
        frame.pack(side="left", expand=True, fill="x", padx=4)
        tk.Label(frame, text=label, font=("Segoe UI", 8),
                 bg=BG_CARD, fg=TEXT_DIM).pack()
        lbl = tk.Label(frame, text=value, font=("Segoe UI", 13, "bold"),
                       bg=BG_CARD, fg=WHITE)
        lbl.pack()
        return lbl

    # ── Data ─────────────────────────────────────────────────
    def _load_users(self):
        try:
            with open("users/users.json") as f:
                users = json.load(f)
            u = next((x for x in users if x.get("active")), None)
            if u:
                self.v_name.set(u.get("name", ""))
                self.v_passport.set(u.get("passport", ""))
                self.v_visa.set(u.get("visa", ""))
                self.v_phone.set(u.get("phone", ""))
                self.v_email.set(u.get("email", ""))
        except Exception:
            pass

    def _save_user(self):
        user = {
            "name":     self.v_name.get().strip() or "Applicant",
            "passport": self.v_passport.get().strip(),
            "visa":     self.v_visa.get().strip(),
            "phone":    self.v_phone.get().strip(),
            "email":    self.v_email.get().strip(),
            "active":   True
        }
        with open("users/users.json", "w") as f:
            json.dump([user], f, indent=2)
        return user

    # ── Logging ──────────────────────────────────────────────
    def _log(self, msg, tag=""):
        ts = time.strftime("%H:%M:%S")
        self.log.configure(state="normal")
        self.log.insert("end", f"[{ts}]  {msg}\n", tag)
        self.log.see("end")
        self.log.configure(state="disabled")

    # ── Controls ─────────────────────────────────────────────
    def _start(self):
        if not self.v_passport.get() or not self.v_visa.get():
            messagebox.showwarning("Missing Data", "Passport aur Visa number enter karo!")
            return
        self.running = True
        self.checks  = 0
        self.btn_start.config(state="disabled")
        self.btn_stop.config(state="normal")
        self.status_badge.config(text="  RUNNING  ", bg=GREEN, fg="#000000")
        self.lbl_uptime.config(text="Running", fg=GREEN)
        self._log("Monitoring shuru ho rahi hai...", "yellow")

        user = self._save_user()
        self.thread = threading.Thread(target=self._loop, args=(user,), daemon=True)
        self.thread.start()

    def _stop(self):
        self.running = False
        self.btn_start.config(state="normal")
        self.btn_stop.config(state="disabled")
        self.status_badge.config(text="  STOPPED  ", bg=GRAY, fg=WHITE)
        self.lbl_uptime.config(text="Stopped", fg=ACCENT)
        self._log("Monitoring band.", "red")
        if self.driver:
            try:
                self.driver.quit()
            except Exception:
                pass
            self.driver = None

    def _loop(self, user):
        try:
            self._log("Browser launch ho raha hai...", "yellow")
            self.driver = create_driver()
            self._log("Browser ready! Slot check shuru...", "green")

            interval = int(self.v_interval.get()) if self.v_interval.get().isdigit() else 20

            while self.running:
                self.checks += 1
                now = time.strftime("%H:%M:%S")
                self.after(0, self.lbl_checks.config, {"text": str(self.checks)})
                self.after(0, self.lbl_last.config,   {"text": now})
                self._log(f"Check #{self.checks} — slot dhundh raha hai...")

                if is_slot_available(self.driver):
                    self._log("🎉 SLOT MIL GAYA! Notifications bhej raha hai...", "green")
                    self.after(0, self.status_badge.config,
                               {"text": "  SLOT FOUND!  ", "bg": YELLOW, "fg": "#000000"})

                    # Update config notification flags
                    config.NOTIFY_EMAIL    = self.v_email_on.get()
                    config.NOTIFY_CALL     = self.v_call_on.get()
                    config.NOTIFY_WHATSAPP = self.v_whatsapp_on.get()

                    notify(user)
                    self._log("✓ Notifications bhej di gayi!", "green")

                    fill_form(self.driver, user)
                    self._log("✓ Form fill ho gaya! Captcha manually enter karo.", "yellow")

                    self.after(0, messagebox.showinfo,
                               "🎉 SLOT AVAILABLE!",
                               f"Slot mil gaya!\n\nBrowser mein Captcha enter karo\naur booking complete karo.\n\nPassport: {user['passport']}")
                    self.after(0, self._stop)
                    break
                else:
                    self._log(f"✗ Slot nahi mila. {interval}s baad dobara...", "gray")
                    for _ in range(interval):
                        if not self.running:
                            break
                        time.sleep(1)

        except Exception as e:
            self._log(f"Error: {e}", "red")
            self.after(0, self._stop)

    def _on_close(self):
        self._stop()
        self.destroy()


if __name__ == "__main__":
    os.makedirs("logs", exist_ok=True)
    logging.basicConfig(
        filename="logs/activity.log",
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(message)s"
    )
    app = QVCMonitor()
    app.mainloop()
