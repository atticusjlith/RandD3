import tkinter as tk
from tkinter import filedialog, ttk
import os

suspicious_words = [
    "urgent", "password", "bank", "verify", "click", "login",
    "free", "account", "security", "alert"
]

selected_folder = ""

def add_keyword():
    word = keyword_entry.get().lower()
    if word:
        suspicious_words.append(word)
        result_text.insert(tk.END, f"[INFO] Added keyword: {word}\n")
        keyword_entry.delete(0, tk.END)

def export_report():
    report = result_text.get("1.0", tk.END)
    file = filedialog.asksaveasfilename(defaultextension=".txt")
    if file:
        with open(file, "w") as f:
            f.write(report)
        result_text.insert(tk.END, "\n[INFO] Report exported\n")

def select_folder():
    global selected_folder
    folder = filedialog.askdirectory()
    if folder:
        selected_folder = folder
        folder_label.config(text=f"Selected Folder: {folder}")

def scan_folder():
    if not selected_folder:
        result_text.insert(tk.END, "[ERROR] Please select a folder first\n")
        return

    result_text.delete("1.0", tk.END)

    total = warnings = safe = errors = 0
    files_to_scan = []

    allowed = []
    if txt_var.get(): allowed.append(".txt")
    if log_var.get(): allowed.append(".log")
    if csv_var.get(): allowed.append(".csv")

    for root_dir, dirs, files in os.walk(selected_folder):
        for file in files:
            if file.endswith(tuple(allowed)):
                files_to_scan.append(os.path.join(root_dir, file))

    progress["maximum"] = len(files_to_scan)
    progress["value"] = 0

    for filepath in files_to_scan:
        total += 1
        filename = os.path.basename(filepath)

        try:
            with open(filepath, 'r', errors="ignore") as file:
                content = file.read().lower()
                found = [word for word in suspicious_words if word in content]

                if found:
                    warnings += 1
                    result_text.insert(tk.END, f"[WARNING] {filename}: {', '.join(found)}\n", "warning")
                else:
                    safe += 1
                    result_text.insert(tk.END, f"[SAFE] {filename}\n", "safe")

        except Exception as e:
            errors += 1
            result_text.insert(tk.END, f"[ERROR] {filename}: {str(e)}\n", "error")

        progress["value"] += 1
        root.update_idletasks()

    result_text.insert(tk.END, "\n------ SUMMARY ------\n")
    result_text.insert(tk.END, f"Total Files: {total}\n")
    result_text.insert(tk.END, f"Warnings: {warnings}\n")
    result_text.insert(tk.END, f"Safe: {safe}\n")
    result_text.insert(tk.END, f"Errors: {errors}\n")

root = tk.Tk()
root.title("Cyber Security File Scanner")
root.geometry("800x650")
root.configure(bg="#1e1e2f")

title = tk.Label(root, text="Cyber Security File Scanner", font=("Arial", 18, "bold"), fg="white", bg="#1e1e2f")
title.pack(pady=10)

button_style = {"bg": "#4CAF50", "fg": "white", "width": 20}

folder_btn = tk.Button(root, text="Select Folder", command=select_folder, **button_style)
folder_btn.pack(pady=5)

folder_label = tk.Label(root, text="No folder selected", fg="white", bg="#1e1e2f")
folder_label.pack(pady=5)

filter_frame = tk.Frame(root, bg="#1e1e2f")
filter_frame.pack(pady=5)

tk.Label(filter_frame, text="File Types:", fg="white", bg="#1e1e2f").pack(side=tk.LEFT)

txt_var = tk.BooleanVar(value=True)
log_var = tk.BooleanVar(value=True)
csv_var = tk.BooleanVar(value=True)

tk.Checkbutton(filter_frame, text=".txt", variable=txt_var, bg="#1e1e2f", fg="white").pack(side=tk.LEFT)
tk.Checkbutton(filter_frame, text=".log", variable=log_var, bg="#1e1e2f", fg="white").pack(side=tk.LEFT)
tk.Checkbutton(filter_frame, text=".csv", variable=csv_var, bg="#1e1e2f", fg="white").pack(side=tk.LEFT)

scan_btn = tk.Button(root, text="Start Scan", command=scan_folder, **button_style)
scan_btn.pack(pady=5)

progress = ttk.Progressbar(root, orient="horizontal", length=400, mode="determinate")
progress.pack(pady=10)

keyword_entry = tk.Entry(root, width=30)
keyword_entry.pack(pady=5)

add_btn = tk.Button(root, text="Add Keyword", command=add_keyword, **button_style)
add_btn.pack(pady=5)

result_text = tk.Text(root, width=95, height=20, bg="#0f172a", fg="white", insertbackground="white")
result_text.pack(pady=10)

result_text.tag_config("warning", foreground="#ff4c4c")
result_text.tag_config("safe", foreground="#00ff9c")
result_text.tag_config("error", foreground="#ffa500")

export_btn = tk.Button(root, text="Export Report", command=export_report, **button_style)
export_btn.pack(pady=5)

root.mainloop()