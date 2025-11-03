# gui.py
import tkinter as tk
from tkinter import ttk, messagebox
import threading
import main  # Import main.py

# ---------- Functions to connect GUI to main.py ----------
def run_checks():
    host = host_entry.get().strip()
    if not host:
        messagebox.showwarning("Input Required", "Please enter a host or IP")
        return

    # Disable buttons while running
    run_button.config(state="disabled")
    results_text.config(state="normal")
    results_text.delete(1.0, tk.END)
    results_text.insert(tk.END, "Running connectivity and speed tests...\n")
    results_text.config(state="disabled")

    def worker():
        # Connectivity check
        status, message = main.check_connectivity(host)

        # Speed test
        try:
            speed_results = main.test_speed()
        except Exception as e:
            speed_results = {"download": 0, "upload": 0, "ping": 0}
            message += f"\nSpeed test failed: {str(e)}"

        # Update results in GUI
        results_text.config(state="normal")
        results_text.insert(tk.END, f"Connectivity: {message}\n")
        results_text.insert(
            tk.END,
            f"Download: {speed_results['download']:.2f} Mbps\n"
            f"Upload: {speed_results['upload']:.2f} Mbps\n"
            f"Ping: {speed_results['ping']} ms\n"
        )
        results_text.config(state="disabled")
        run_button.config(state="normal")

    threading.Thread(target=worker).start()

# ---------- GUI Setup ----------
root = tk.Tk()
root.title("Internet Connectivity & Speed Tester")
root.geometry("500x400")
root.resizable(False, False)
root.configure(bg="#2c3e50")

# Title Label
title_label = tk.Label(
    root, text="Internet Checker & Speed Test",
    font=("Helvetica", 18, "bold"),
    bg="#2c3e50", fg="#ecf0f1"
)
title_label.pack(pady=20)

# Host Entry
host_frame = tk.Frame(root, bg="#2c3e50")
host_frame.pack(pady=10)

host_label = tk.Label(host_frame, text="Enter Host/IP:", font=("Helvetica", 12), bg="#2c3e50", fg="#ecf0f1")
host_label.pack(side=tk.LEFT, padx=5)

host_entry = ttk.Entry(host_frame, width=30)
host_entry.pack(side=tk.LEFT, padx=5)

# Run Button
run_button = ttk.Button(root, text="Run Test", command=run_checks)
run_button.pack(pady=10)

# Results Text Box

results_text = tk.Text(root, height=12, width=60, state="disabled", bg="#34495e", fg="#ecf0f1", font=("Consolas", 11))
results_text.pack(pady=10)

# Start GUI loop
root.mainloop()
