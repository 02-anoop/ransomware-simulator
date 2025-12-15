import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from file_manager import encrypt_directory
from recovery_tool import decrypt_directory

class RansomwareSimulator:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Ethical Ransomware Simulator")
        self.window.geometry("650x500")
        self.window.configure(bg="#1a1a1a")
        self.window.resizable(False, False)

        tk.Label(
            self.window,
            text="Ethical Ransomware Simulator\n(Educational Only)",
            font=("Arial", 18, "bold"),
            fg="#ff4444",
            bg="#1a1a1a"
        ).pack(pady=20)

        tk.Label(
            self.window,
            text="⚠ Use ONLY on test_folder with dummy files",
            fg="yellow",
            bg="#1a1a1a"
        ).pack()

        btn_frame = tk.Frame(self.window, bg="#1a1a1a")
        btn_frame.pack(pady=30)

        tk.Button(
            btn_frame,
            text="Simulate Attack (Encrypt)",
            width=30,
            height=2,
            bg="#ff4444",
            fg="white",
            command=self.encrypt
        ).pack(pady=10)

        tk.Button(
            btn_frame,
            text="Recover Files (Decrypt)",
            width=30,
            height=2,
            bg="#00aa00",
            fg="white",
            command=self.decrypt
        ).pack(pady=10)

        pass_frame = tk.Frame(self.window, bg="#1a1a1a")
        pass_frame.pack(pady=10)

        tk.Label(pass_frame, text="Password:", fg="white", bg="#1a1a1a").pack(side=tk.LEFT)
        self.pass_entry = tk.Entry(pass_frame, show="*", width=20)
        self.pass_entry.insert(0, "mysecretkey123")
        self.pass_entry.pack(side=tk.LEFT, padx=10)

        self.progress = ttk.Progressbar(self.window, mode="indeterminate", length=400)
        self.progress.pack(pady=20)

        self.status = tk.Label(self.window, text="Ready", fg="#00ff00", bg="#1a1a1a")
        self.status.pack()

    def encrypt(self):
        folder = filedialog.askdirectory()
        if "test_folder" not in folder:
            messagebox.showwarning("Safety", "Select only test_folder")
            return

        self.progress.start()
        self.status.config(text="Encrypting...", fg="red")
        self.window.update()

        encrypt_directory(folder)

        self.progress.stop()
        self.status.config(text="Encryption complete", fg="red")
        messagebox.showinfo("Done", "Files encrypted (simulation)")

    def decrypt(self):
        folder = filedialog.askdirectory()
        password = self.pass_entry.get()

        self.progress.start()
        self.status.config(text="Decrypting...", fg="yellow")
        self.window.update()

        success, msg = decrypt_directory(folder, password)

        self.progress.stop()
        self.status.config(text=msg, fg="green" if success else "red")

        if success:
            messagebox.showinfo("Success", msg)
        else:
            messagebox.showerror("Failed", msg)

    def run(self):
        self.window.mainloop()
