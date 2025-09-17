import tkinter as tk
import random
import time


SAMPLE_TEXTS = [
    "The quick brown fox jumps over the lazy dog.",
    "Typing fast requires both accuracy and practice.",
    "Python makes programming fun and productive.",
    "Consistency is the key to becoming a faster typist.",
    "Practice every day to improve your typing speed."
]

class TypingSpeedTest:
    def __init__(self, root):
        self.root = root
        self.root.title("Typing Speed Calculator")
        self.root.geometry("700x400")
        self.root.configure(bg="#f4f4f4")

        self.sample_text = ""
        self.start_time = None

       
        self.title_label = tk.Label(root, text="🚀 Typing Speed Calculator", 
                                    font=("Arial", 18, "bold"), bg="#f4f4f4", fg="#333")
        self.title_label.pack(pady=10)

        self.text_label = tk.Label(root, text="", wraplength=650, justify="center",
                                   font=("Arial", 14), bg="#e8f0fe", fg="#111", relief="solid", bd=1, padx=10, pady=10)
        self.text_label.pack(pady=10)

    
        self.input_box = tk.Text(root, height=5, width=70, font=("Consolas", 12))
        self.input_box.pack(pady=10)

       
        self.start_button = tk.Button(root, text="▶ Start Test", command=self.start_test,
                                      font=("Arial", 12, "bold"), bg="#4CAF50", fg="white", relief="raised", padx=10, pady=5)
        self.start_button.pack(side="left", padx=50, pady=20)

        self.check_button = tk.Button(root, text="✔ Check Result", command=self.check_result,
                                      font=("Arial", 12, "bold"), bg="#2196F3", fg="white", relief="raised", padx=10, pady=5)
        self.check_button.pack(side="left", padx=20, pady=20)

        self.retry_button = tk.Button(root, text="🔄 Retry", command=self.start_test,
                                      font=("Arial", 12, "bold"), bg="#FF9800", fg="white", relief="raised", padx=10, pady=5)
        self.retry_button.pack(side="left", padx=20, pady=20)

     
        self.result_label = tk.Label(root, text="", font=("Arial", 13), bg="#f4f4f4", fg="#222")
        self.result_label.pack(pady=15)

    def start_test(self):
        """Start a new typing test with random text."""
        self.sample_text = random.choice(SAMPLE_TEXTS)
        self.text_label.config(text=self.sample_text)
        self.input_box.delete("1.0", tk.END)
        self.result_label.config(text="")
        self.start_time = time.time()

    def calculate_errors(self, sample, user_input):
        """Count character-level errors between sample and input."""
        errors = 0
        for i in range(min(len(sample), len(user_input))):
            if sample[i] != user_input[i]:
                errors += 1
        errors += abs(len(sample) - len(user_input))
        return errors

    def check_result(self):
        """Calculate speed, errors, accuracy and display."""
        if not self.start_time:
            self.result_label.config(text="⚠ Please click 'Start Test' first!")
            return

        end_time = time.time()
        user_input = self.input_box.get("1.0", tk.END).strip()
        time_taken = end_time - self.start_time

        total_chars = len(user_input)
        errors = self.calculate_errors(self.sample_text, user_input)
        cps = total_chars / time_taken if time_taken > 0 else 0
        wpm = (total_chars / 5) / (time_taken / 60) if time_taken > 0 else 0
        accuracy = ((total_chars - errors) / total_chars) * 100 if total_chars > 0 else 0

        result_text = (
            f"⏱ Time Taken: {time_taken:.2f} seconds\n"
            f"⚡ Speed: {cps:.2f} characters/sec\n"
            f"⌨ WPM: {wpm:.2f}\n"
            f"✅ Accuracy: {accuracy:.2f}%\n"
            f"❌ Errors: {errors}"
        )
        self.result_label.config(text=result_text)


if __name__ == "__main__":
    root = tk.Tk()
    app = TypingSpeedTest(root)
    root.mainloop()
