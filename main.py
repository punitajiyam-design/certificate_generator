import os
import sys
import threading
import subprocess
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

# Ensure local modules are on path
sys.path.insert(0, os.path.dirname(__file__))
from generator import read_names_from_excel, generate_certificates

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "output")


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Certificate Generator — Claude AI Workshop")
        self.resizable(False, False)
        self.configure(bg="#1B2A5E")
        self._build_ui()

    def _build_ui(self):
        NAVY = "#1B2A5E"
        GOLD = "#C9A84C"
        WHITE = "#FFFFFF"
        LIGHT = "#F0EDE0"

        # Title banner
        banner = tk.Frame(self, bg=NAVY, pady=14)
        banner.pack(fill="x")
        tk.Label(
            banner,
            text="★  CLAUDE AI Workshop  ★",
            font=("Georgia", 18, "bold"),
            fg=GOLD, bg=NAVY
        ).pack()
        tk.Label(
            banner,
            text="Certificate Generator  |  L J University  |  13–17 April 2026",
            font=("Georgia", 10),
            fg=LIGHT, bg=NAVY
        ).pack()

        # Body frame
        body = tk.Frame(self, bg=LIGHT, padx=30, pady=20)
        body.pack(fill="both", expand=True)

        # Excel file row
        tk.Label(body, text="Excel File:", font=("Arial", 11, "bold"),
                 bg=LIGHT, fg=NAVY).grid(row=0, column=0, sticky="w", pady=(0, 6))

        self.file_var = tk.StringVar(value="No file selected")
        file_label = tk.Label(body, textvariable=self.file_var,S
                              font=("Arial", 10), bg=WHITE, fg="#444",
                              relief="sunken", width=46, anchor="w", padx=6)
        file_label.grid(row=1, column=0, sticky="ew", padx=(0, 8))

        browse_btn = tk.Button(
            body, text="Browse…", font=("Arial", 10, "bold"),
            bg=NAVY, fg=WHITE, activebackground=GOLD,
            relief="flat", padx=12, pady=4,
            command=self._browse_file
        )
        browse_btn.grid(row=1, column=1, sticky="ew")

        # Info label
        self.info_var = tk.StringVar(value="")
        tk.Label(body, textvariable=self.info_var, font=("Arial", 9, "italic"),
                 bg=LIGHT, fg="#555").grid(row=2, column=0, columnspan=2,
                                           sticky="w", pady=(4, 0))

        # Progress bar
        self.progress = ttk.Progressbar(body, length=400, mode="determinate")
        self.progress.grid(row=3, column=0, columnspan=2, pady=(16, 4), sticky="ew")

        self.status_var = tk.StringVar(value="Ready.")
        tk.Label(body, textvariable=self.status_var, font=("Arial", 10),
                 bg=LIGHT, fg=NAVY).grid(row=4, column=0, columnspan=2, sticky="w")

        # Buttons row
        btn_frame = tk.Frame(body, bg=LIGHT)
        btn_frame.grid(row=5, column=0, columnspan=2, pady=(18, 0), sticky="ew")

        self.gen_btn = tk.Button(
            btn_frame, text="Generate Certificates", font=("Arial", 11, "bold"),
            bg=GOLD, fg=NAVY, activebackground="#e8c040",
            relief="flat", padx=20, pady=8,
            command=self._start_generation
        )
        self.gen_btn.pack(side="left", padx=(0, 12))

        self.open_btn = tk.Button(
            btn_frame, text="Open Output Folder", font=("Arial", 10),
            bg="#ddd", fg="#333", activebackground="#bbb",
            relief="flat", padx=14, pady=8,
            command=self._open_output,
            state="disabled"
        )
        self.open_btn.pack(side="left")

        # Excel format hint
        hint = tk.Label(
            body,
            text="Excel format: Column A = 'Name' (header in row 1, names from row 2)",
            font=("Arial", 8), bg=LIGHT, fg="#888"
        )
        hint.grid(row=6, column=0, columnspan=2, sticky="w", pady=(14, 0))

        body.columnconfigure(0, weight=1)
        self._excel_path = None

    def _browse_file(self):
        path = filedialog.askopenfilename(
            title="Select Excel File",
            filetypes=[("Excel Files", "*.xlsx *.xls"), ("All Files", "*.*")]
        )
        if path:
            self._excel_path = path
            self.file_var.set(path)
            try:
                names = read_names_from_excel(path)
                self.info_var.set(f"Found {len(names)} participant(s) in the file.")
            except Exception as e:
                self.info_var.set(f"Could not read file: {e}")
                self._excel_path = None

    def _start_generation(self):
        if not self._excel_path:
            messagebox.showwarning("No File", "Please select an Excel file first.")
            return

        try:
            names = read_names_from_excel(self._excel_path)
        except Exception as e:
            messagebox.showerror("Read Error", f"Failed to read Excel:\n{e}")
            return

        if not names:
            messagebox.showinfo("Empty", "No names found in the Excel file.")
            return

        self.gen_btn.config(state="disabled")
        self.open_btn.config(state="disabled")
        self.progress["value"] = 0
        self.progress["maximum"] = len(names)
        self.status_var.set(f"Generating 0 / {len(names)}…")

        def run():
            def on_progress(current, total):
                self.progress["value"] = current
                self.status_var.set(f"Generating {current} / {total}…")
                self.update_idletasks()

            try:
                created = generate_certificates(names, OUTPUT_DIR, on_progress)
                self.status_var.set(
                    f"Done! {len(created)} certificate(s) saved to output/")
                self.open_btn.config(state="normal")
            except Exception as e:
                messagebox.showerror("Error", f"Generation failed:\n{e}")
                self.status_var.set("Error during generation.")
            finally:
                self.gen_btn.config(state="normal")

        threading.Thread(target=run, daemon=True).start()

    def _open_output(self):
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        if sys.platform == "win32":
            os.startfile(OUTPUT_DIR)
        elif sys.platform == "darwin":
            subprocess.Popen(["open", OUTPUT_DIR])
        else:
            subprocess.Popen(["xdg-open", OUTPUT_DIR])


if __name__ == "__main__":
    app = App()
    app.mainloop()
