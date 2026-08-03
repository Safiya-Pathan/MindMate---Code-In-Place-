import tkinter as tk
from tkinter import ttk, messagebox
import random

class MindMateApp:
    def __init__(self, root):
        self.root = root
        self.root.title("MindMate - Personal Wellness Companion")
        self.root.geometry("650x550")
        self.root.configure(bg="#f4f6f9")
        
        # State variables
        self.water_count = 0
        self.journal_entries = []

        # Style configuration
        self.style = ttk.Style()
        self.style.theme_use("clam")
        
        # Configure fonts and colors
        self.style.configure("TNotebook", background="#f4f6f9", borderwidth=0)
        self.style.configure("TNotebook.Tab", font=("Helvetica", 11, "bold"), padding=[15, 10])
        self.style.configure("TButton", font=("Helvetica", 10, "bold"), padding=6)

        # Main Title Header
        header_frame = tk.Frame(root, bg="#2c3e50", pady=15)
        header_frame.pack(fill=tk.X)
        
        title_label = tk.Label(header_frame, text="💙 MindMate Wellness Portfolio", font=("Helvetica", 16, "bold"), fg="white", bg="#2c3e50")
        title_label.pack()
        
        subtitle_label = tk.Label(header_frame, text="Showcasing core logic, state management, and user interaction", font=("Helvetica", 9), fg="#bdc3c7", bg="#2c3e50")
        subtitle_label.pack()

        # Create Tab Control (Notebook)
        self.notebook = ttk.Notebook(root)
        
        self.tab_mood = ttk.Frame(self.notebook)
        self.tab_water = ttk.Frame(self.notebook)
        self.tab_breath = ttk.Frame(self.notebook)
        self.tab_journal = ttk.Frame(self.notebook)

        self.notebook.add(self.tab_mood, text="🧠 Mood Validation")
        self.notebook.add(self.tab_water, text="💧 Hydration")
        self.notebook.add(self.tab_breath, text="🌿 Breathing")
        self.notebook.add(self.tab_journal, text="🔒 Secure Vault")
        
        self.notebook.pack(expand=1, fill="both", padx=15, pady=15)

        # Build individual tab layouts
        self.setup_mood_tab()
        self.setup_water_tab()
        self.setup_breath_tab()
        self.setup_journal_tab()

    def setup_mood_tab(self):
        frame = tk.Frame(self.tab_mood, bg="white", padx=20, pady=20)
        frame.pack(expand=True, fill="both")

        tk.Label(frame, text="How is your mind feeling right now?", font=("Helvetica", 13, "bold"), fg="#2c3e50", bg="white").pack(anchor="w", pady=5)
        
        self.mood_var = tk.StringVar(value="Stressed")
        moods = [
            ("Stressed & Overwhelmed", "Stressed"),
            ("Positive & Energetic", "Happy"),
            ("Feeling Low / Blue", "Low"),
            ("Calm & Peaceful", "Calm")
        ]

        for text, val in moods:
            tk.Radiobutton(frame, text=text, variable=self.mood_var, value=val, font=("Helvetica", 11), bg="white", activebackground="white").pack(anchor="w", pady=3)

        btn = ttk.Button(frame, text="Get Validation Guidance", command=self.run_mood_logic)
        btn.pack(pady=15)

        self.mood_output = tk.Label(frame, text="", font=("Helvetica", 11, "italic"), fg="#4f46e5", bg="white", wraplength=500, justify="left")
        self.mood_output.pack(pady=10)

    def run_mood_logic(self):
        val = self.mood_var.get()
        responses = {
            "Stressed": "💡 Guidance: You don't have to carry the whole world today. Take a deep breath. One step at a time.",
            "Happy": "💡 Guidance: It's wonderful to see you shining! Keep spreading that beautiful energy.",
            "Low": "💡 Guidance: Be gentle with yourself today. It's okay to rest; brighter days are ahead.",
            "Calm": "💡 Guidance: Embrace this peaceful momentum. Peace is your natural state of mind."
        }
        self.mood_output.config(text=responses.get(val, ""))

    def setup_water_tab(self):
        frame = tk.Frame(self.tab_water, bg="white", padx=20, pady=20)
        frame.pack(expand=True, fill="both")

        tk.Label(frame, text="Daily Hydration State Tracker", font=("Helvetica", 13, "bold"), fg="#2c3e50", bg="white").pack(anchor="w", pady=5)
        tk.Label(frame, text="Tracks session-based state increments to manage wellness goals.", font=("Helvetica", 10), fg="#7f8c8d", bg="white").pack(anchor="w", pady=2)

        self.water_label = tk.Label(frame, text="Current Intake: 0 / 8 Glasses", font=("Helvetica", 16, "bold"), fg="#0284c7", bg="white")
        self.water_label.pack(pady=25)

        btn_frame = tk.Frame(frame, bg="white")
        btn_frame.pack(pady=10)

        ttk.Button(btn_frame, text="💧 Log a Glass", command=self.add_water).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="🔄 Reset", command=self.reset_water).pack(side=tk.LEFT, padx=5)

    def add_water(self):
        self.water_count += 1
        self.water_label.config(text=f"Current Intake: {self.water_count} / 8 Glasses")

    def reset_water(self):
        self.water_count = 0
        self.water_label.config(text="Current Intake: 0 / 8 Glasses")

    def setup_breath_tab(self):
        frame = tk.Frame(self.tab_breath, bg="white", padx=20, pady=20)
        frame.pack(expand=True, fill="both")

        tk.Label(frame, text="Timed Breathing Relaxation Loop", font=("Helvetica", 13, "bold"), fg="#2c3e50", bg="white").pack(anchor="w", pady=5)
        tk.Label(frame, text="Controls timed intervals for breathing coordination and relaxation states.", font=("Helvetica", 10), fg="#7f8c8d", bg="white").pack(anchor="w", pady=2)

        self.breath_status = tk.Label(frame, text="Press start to begin relaxation cycle.", font=("Helvetica", 12), fg="#16a34a", bg="white")
        self.breath_status.pack(pady=30)

        ttk.Button(frame, text="Start Breathing Cycle", command=self.run_breath_logic).pack(pady=10)

    def run_breath_logic(self):
        self.breath_status.config(text="🌿 Inhale slowly... (Expanding)")
        self.root.update()
        self.root.after(2000, lambda: self.update_breath_step("🌿 Hold your breath gently...", 1500, self.step_out))

    def update_breath_step(self, text, delay, next_func):
        self.breath_status.config(text=text)
        self.root.update()
        self.root.after(delay, next_func)

    def step_out(self):
        self.breath_status.config(text="🌿 Breathe OUT and release tension...")
        self.root.update()
        self.root.after(2000, lambda: self.breath_status.config(text="✨ Cycle complete! Notice how your body feels lighter."))

    def setup_journal_tab(self):
        frame = tk.Frame(self.tab_journal, bg="white", padx=20, pady=20)
        frame.pack(expand=True, fill="both")

        tk.Label(frame, text="Secure Journal Data Vault", font=("Helvetica", 13, "bold"), fg="#2c3e50", bg="white").pack(anchor="w", pady=5)
        tk.Label(frame, text="Simulates dynamic list appending for runtime text entry management.", font=("Helvetica", 10), fg="#7f8c8d", bg="white").pack(anchor="w", pady=2)

        self.journal_input = tk.Entry(frame, font=("Helvetica", 11), width=45)
        self.journal_input.pack(pady=10, anchor="w")

        ttk.Button(frame, text="Save to Vault", command=self.save_journal).pack(anchor="w", pady=5)

        tk.Label(frame, text="Stored Entries:", font=("Helvetica", 11, "bold"), fg="#2c3e50", bg="white").pack(anchor="w", pady=(15, 5))
        
        self.vault_listbox = tk.Listbox(frame, font=("Helvetica", 10), width=60, height=6)
        self.vault_listbox.pack(anchor="w")

    def save_journal(self):
        entry = self.journal_input.get().strip()
        if entry:
            self.journal_entries.append(entry)
            self.vault_listbox.insert(tk.END, f"• {entry}")
            self.journal_input.delete(0, tk.END)
            messagebox.showinfo("Success", "Thought securely appended to local state list.")
        else:
            messagebox.showwarning("Warning", "Entry cannot be empty.")

if __name__ == "__main__":
    root = tk.Tk()
    app = MindMateApp(root)
    root.mainloop()
