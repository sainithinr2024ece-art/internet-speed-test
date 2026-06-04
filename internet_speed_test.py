import tkinter as tk
from tkinter import messagebox
import speedtest

# ---------- Function to Run Speed Test ----------
def run_speed_test():
    try:
        st = speedtest.Speedtest()
        st.get_best_server()
        download_speed = st.download() / 1_000_000  # Convert to Mbps
        upload_speed = st.upload() / 1_000_000      # Convert to Mbps
        ping_result = st.results.ping

        # Update labels with results
        download_label.config(text=f"Download Speed: {download_speed:.2f} Mbps")
        upload_label.config(text=f"Upload Speed: {upload_speed:.2f} Mbps")
        ping_label.config(text=f"Ping: {ping_result:.2f} ms")

    except Exception as e:
        messagebox.showerror("Error", f"Speed Test Failed:\n{e}")

# ---------- GUI Setup ----------
root = tk.Tk()
root.title("Internet Speed Test")
root.geometry("400x250")
root.resizable(False, False)
root.config(bg="#f0f0f0")

# Title Label
tk.Label(root, text="Internet Speed Tester", font=("Arial", 16, "bold"), bg="#f0f0f0").pack(pady=10)

# Result Labels
download_label = tk.Label(root, text="Download Speed: -- Mbps", font=("Arial", 12), bg="#f0f0f0")
download_label.pack(pady=5)

upload_label = tk.Label(root, text="Upload Speed: -- Mbps", font=("Arial", 12), bg="#f0f0f0")
upload_label.pack(pady=5)

ping_label = tk.Label(root, text="Ping: -- ms", font=("Arial", 12), bg="#f0f0f0")
ping_label.pack(pady=5)

# Button to Run Speed Test
tk.Button(root, text="Run Speed Test", command=run_speed_test, font=("Arial", 12), bg="#4CAF50", fg="white").pack(pady=15)

# Run the GUI loop
root.mainloop()
