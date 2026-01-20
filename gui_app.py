import tkinter as tk
from tkinter import filedialog, scrolledtext, messagebox
import renamer_core

class SVGRenamerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Advanced SVG Renamer")
        self.root.geometry("650x600")

        # --- 1. Source Folder ---
        self.create_label("1. Source Folder containing SVGs:")
        frame_src = tk.Frame(root)
        frame_src.pack(fill="x", padx=15)
        
        self.src_var = tk.StringVar()
        tk.Entry(frame_src, textvariable=self.src_var).pack(side="left", fill="x", expand=True)
        tk.Button(frame_src, text="Browse...", command=lambda: self.browse_folder(self.src_var)).pack(side="left", padx=5)

        # --- 2. Find & Replace Settings ---
        self.create_label("2. Renaming Rules:")
        frame_rules = tk.Frame(root)
        frame_rules.pack(fill="x", padx=15, pady=5)

        # Find
        tk.Label(frame_rules, text="Find text:").grid(row=0, column=0, sticky="e")
        self.find_var = tk.StringVar(value=" ") # Default to space
        tk.Entry(frame_rules, textvariable=self.find_var, width=15).grid(row=0, column=1, sticky="w", padx=5)
        
        # Replace
        tk.Label(frame_rules, text="Replace with:").grid(row=0, column=2, sticky="e")
        self.replace_var = tk.StringVar(value="-") # Default to hyphen
        tk.Entry(frame_rules, textvariable=self.replace_var, width=15).grid(row=0, column=3, sticky="w", padx=5)

        # Note
        tk.Label(root, text="(Leave 'Replace with' empty to simply delete the 'Find' text)", 
                 fg="gray", font=("Arial", 8)).pack(anchor="w", padx=15)

        # --- 3. Output Folder ---
        self.create_label("3. Output Folder (Optional):")
        frame_out = tk.Frame(root)
        frame_out.pack(fill="x", padx=15)
        
        self.out_var = tk.StringVar()
        tk.Entry(frame_out, textvariable=self.out_var).pack(side="left", fill="x", expand=True)
        tk.Button(frame_out, text="Browse...", command=lambda: self.browse_folder(self.out_var)).pack(side="left", padx=5)
        
        tk.Label(root, text="(Leave empty to create a 'renamed_output' folder inside Source)", 
                 fg="gray", font=("Arial", 8)).pack(anchor="w", padx=15)

        # --- 4. Controls ---
        frame_ctrl = tk.Frame(root, pady=15)
        frame_ctrl.pack(fill="x", padx=15)

        self.dry_run_var = tk.BooleanVar(value=True)
        tk.Checkbutton(frame_ctrl, text="Dry Run (Test Mode)", variable=self.dry_run_var).pack(side="left")
        
        btn_run = tk.Button(frame_ctrl, text="START PROCESS", command=self.start_process, 
                            bg="#007bff", fg="black", font=("Arial", 10, "bold"), padx=15)
        btn_run.pack(side="right")

        # --- 5. Logs ---
        tk.Label(root, text="Activity Log:").pack(anchor="w", padx=15)
        self.log_area = scrolledtext.ScrolledText(root, height=12)
        self.log_area.pack(fill="both", expand=True, padx=15, pady=(0, 15))

    def create_label(self, text):
        tk.Label(self.root, text=text, font=("Arial", 10, "bold"), pady=5).pack(anchor="w", padx=10)

    def browse_folder(self, var_store):
        folder = filedialog.askdirectory()
        if folder:
            var_store.set(folder)

    def log(self, message):
        self.log_area.insert(tk.END, message + "\n")
        self.log_area.see(tk.END)

    def start_process(self):
        # Get all inputs
        src = self.src_var.get()
        find_txt = self.find_var.get()
        repl_txt = self.replace_var.get()
        out_folder = self.out_var.get()
        is_dry = self.dry_run_var.get()

        if not src:
            messagebox.showwarning("Missing Input", "Please select a Source Folder.")
            return
        if not find_txt:
            messagebox.showwarning("Missing Input", "Please specify text to Find.")
            return

        self.log_area.delete('1.0', tk.END)
        
        # Run Logic
        for msg in renamer_core.run_renamer(src, find_txt, repl_txt, out_folder, is_dry):
            self.log(msg)
            self.root.update()

if __name__ == "__main__":
    root = tk.Tk()
    app = SVGRenamerApp(root)
    root.mainloop()