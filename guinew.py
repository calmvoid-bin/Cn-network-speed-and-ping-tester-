# # gui.py
# import tkinter as tk
# from tkinter import ttk, messagebox
# import threading
# import main  # Import main.py

# # ---------- Functions to connect GUI to main.py ----------
# def run_checks():
#     host = host_entry.get().strip()
#     if not host:
#         messagebox.showwarning("Input Required", "Please enter a host or IP address.")
#         return

#     # Disable button and show progress
#     run_button.config(state="disabled")
#     progress_bar.start(10)
#     status_label.config(text="Running tests... Please wait ⏳", fg="#f1c40f")

#     results_text.config(state="normal")
#     results_text.delete(1.0, tk.END)
#     results_text.insert(tk.END, "Running connectivity and speed tests...\n")
#     results_text.config(state="disabled")

#     def worker():
#         try:
#             # Connectivity check
#             status, message = main.check_connectivity(host)

#             # Speed test
#             try:
#                 speed_results = main.test_speed()
#             except Exception as e:
#                 speed_results = {"download": 0, "upload": 0, "ping": 0}
#                 message += f"\n⚠️ Speed test failed: {str(e)}"

#             # Update GUI
#             results_text.config(state="normal")
#             results_text.insert(tk.END, f"\n🌐 Connectivity: {message}\n")
#             results_text.insert(
#                 tk.END,
#                 f"\n📥 Download: {speed_results['download']:.2f} Mbps"
#                 f"\n📤 Upload: {speed_results['upload']:.2f} Mbps"
#                 f"\n🏓 Ping: {speed_results['ping']} ms\n"
#             )
#             results_text.config(state="disabled")

#             # Update status
#             if status:
#                 status_label.config(text="✅ Test completed successfully!", fg="#2ecc71")
#             else:
#                 status_label.config(text="❌ Connectivity issue detected!", fg="#e74c3c")

#         except Exception as e:
#             status_label.config(text=f"Error: {e}", fg="#e74c3c")

#         finally:
#             # Stop progress and re-enable button
#             progress_bar.stop()
#             run_button.config(state="normal")

#     threading.Thread(target=worker, daemon=True).start()


# # ---------- GUI Setup ----------
# root = tk.Tk()
# root.title("🌐 Internet Connectivity & Speed Tester")
# root.geometry("550x500")
# root.resizable(False, False)
# root.configure(bg="#1e272e")

# # ---------- Styling ----------
# style = ttk.Style()
# style.theme_use("clam")

# style.configure("TButton",
#                 font=("Segoe UI", 11, "bold"),
#                 padding=6,
#                 background="#0984e3",
#                 foreground="#ffffff")
# style.map("TButton",
#           background=[("active", "#74b9ff")])

# style.configure("TEntry", font=("Segoe UI", 11))
# style.configure("TProgressbar", troughcolor="#2f3640", background="#00cec9")

# # ---------- Title ----------
# title_label = tk.Label(
#     root,
#     text="Internet Connectivity & Speed Test",
#     font=("Segoe UI", 18, "bold"),
#     bg="#1e272e",
#     fg="#00cec9"
# )
# title_label.pack(pady=20)

# # ---------- Host Input ----------
# host_frame = tk.Frame(root, bg="#1e272e")
# host_frame.pack(pady=10)

# host_label = tk.Label(
#     host_frame,
#     text="Enter Host/IP:",
#     font=("Segoe UI", 12, "bold"),
#     bg="#1e272e",
#     fg="#dfe6e9"
# )
# host_label.pack(side=tk.LEFT, padx=5)

# host_entry = ttk.Entry(host_frame, width=35)
# host_entry.pack(side=tk.LEFT, padx=5)
# host_entry.insert(0, "google.com")

# # ---------- Run Button ----------
# run_button = ttk.Button(root, text="🚀 Run Test", command=run_checks)
# run_button.pack(pady=10)

# # ---------- Progress Bar ----------
# progress_bar = ttk.Progressbar(root, mode="indeterminate", length=300)
# progress_bar.pack(pady=5)

# # ---------- Status Label ----------
# status_label = tk.Label(
#     root,
#     text="Waiting to start...",
#     font=("Segoe UI", 11),
#     bg="#1e272e",
#     fg="#dfe6e9"
# )
# status_label.pack(pady=5)

# # ---------- Results Text Box ----------
# results_frame = tk.Frame(root, bg="#1e272e")
# results_frame.pack(pady=10)

# results_text = tk.Text(
#     results_frame,
#     height=12,
#     width=65,
#     state="disabled",
#     bg="#2f3640",
#     fg="#dfe6e9",
#     font=("Consolas", 11),
#     relief="flat",
#     wrap="word"
# )
# results_text.pack(padx=10, pady=10)

# # ---------- Footer ----------
# footer_label = tk.Label(
#     root,
#     text="Made with ❤️  using Python & Tkinter",
#     font=("Segoe UI", 9),
#     bg="#1e272e",
#     fg="#636e72"
# )
# footer_label.pack(side="bottom", pady=5)

# # ---------- Start GUI ----------
# root.mainloop()
# gui.py
import tkinter as tk
from tkinter import ttk, messagebox
import threading
import main  # Import main.py

# ---------- Functions to connect GUI to main.py ----------
def run_checks():
    host = host_entry.get().strip()
    if not host:
        messagebox.showwarning("Input Required", "Please enter a host or IP address.")
        return

    run_button.config(state="disabled")
    results_text.config(state="normal")
    results_text.delete(1.0, tk.END)
    results_text.insert(tk.END, "Running connectivity and speed tests...\n")
    results_text.config(state="disabled")

    def worker():
        status, message = main.check_connectivity(host)

        try:
            speed_results = main.test_speed()
        except Exception as e:
            speed_results = {"download": 0, "upload": 0, "ping": 0}
            message += f"\nSpeed test failed: {str(e)}"

        results_text.config(state="normal")
        results_text.insert(tk.END, f"\nConnectivity: {message}\n")
        results_text.insert(
            tk.END,
            f"\nDownload: {speed_results['download']:.2f} Mbps"
            f"\nUpload:   {speed_results['upload']:.2f} Mbps"
            f"\nPing:     {speed_results['ping']} ms\n"
        )
        results_text.config(state="disabled")
        run_button.config(state="normal")

    threading.Thread(target=worker, daemon=True).start()


# ---------- GUI Setup ----------
root = tk.Tk()
root.title("Internet Connectivity & Speed Tester")
root.geometry("520x420")
root.resizable(False, False)
root.configure(bg="#1e1e2f")  # dark background

# ---------- Style ----------
style = ttk.Style()
style.theme_use("clam")

# Professional button style
style.configure(
    "TButton",
    font=("Segoe UI", 11, "bold"),
    background="#0078D7",
    foreground="white",
    padding=6,
)
style.map(
    "TButton",
    background=[("active", "#005A9E")],
    foreground=[("active", "white")]
)

style.configure("TEntry", font=("Segoe UI", 11))
style.configure("TLabel", background="#1e1e2f", foreground="#f0f0f0", font=("Segoe UI", 11))

# ---------- Title ----------
title_label = tk.Label(
    root,
    text="Internet Connectivity & Speed Test",
    font=("Segoe UI", 18, "bold"),
    bg="#1e1e2f",
    fg="#00B4D8"
)
title_label.pack(pady=20)

# ---------- Host Input ----------
host_frame = tk.Frame(root, bg="#1e1e2f")
host_frame.pack(pady=10)

host_label = tk.Label(
    host_frame,
    text="Enter Host/IP:",
    font=("Segoe UI", 12),
    bg="#1e1e2f",
    fg="#E0E0E0"
)
host_label.pack(side=tk.LEFT, padx=5)

host_entry = ttk.Entry(host_frame, width=30)
host_entry.pack(side=tk.LEFT, padx=5)
host_entry.insert(0, "google.com")

# ---------- Run Button ----------
run_button = ttk.Button(root, text="Run Test", command=run_checks)
run_button.pack(pady=10)

# ---------- Results Text Box ----------
results_text = tk.Text(
    root,
    height=12,
    width=60,
    state="disabled",
    bg="#252539",
    fg="#E0E0E0",
    font=("Consolas", 11),
    relief="flat",
    wrap="word"
)
results_text.pack(pady=10)

# ---------- Footer ----------
footer_label = tk.Label(
    root,
    text="© 2025 Network Tools",
    font=("Segoe UI", 9),
    bg="#1e1e2f",
    fg="#777"
)
footer_label.pack(side="bottom", pady=5)

# ---------- Start GUI ----------
root.mainloop()
