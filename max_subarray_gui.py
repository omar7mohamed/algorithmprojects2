import tkinter as tk
from tkinter import ttk, messagebox
import random
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


class MaxSubarrayVisualizer:
    def __init__(self, root):
        self.root = root
        self.root.title("Maximum Subarray Sum Visualizer")
        self.root.geometry("900x650")
        self.root.configure(bg='#f4f4f4')

        self.array = []

        self.setup_ui()

    def setup_ui(self):
        title = ttk.Label(self.root, text="Maximum Subarray Visualizer", font=("Arial", 18, "bold"))
        title.pack(pady=10)

        input_frame = ttk.LabelFrame(self.root, text="Input Array")
        input_frame.pack(pady=10, padx=10, fill="x")

        ttk.Label(input_frame, text="Enter array (comma-separated):").grid(row=0, column=0, padx=5, pady=10, sticky="w")
        self.array_entry = ttk.Entry(input_frame, width=60)
        self.array_entry.grid(row=0, column=1, padx=5, pady=10)

        ttk.Button(input_frame, text="Use Random Array", command=self.use_random_array).grid(row=0, column=2, padx=10)

        algo_frame = ttk.LabelFrame(self.root, text="Algorithms")
        algo_frame.pack(pady=10, padx=10, fill="x")

        ttk.Button(algo_frame, text="Run Kadane's Algorithm", command=self.run_kadane).grid(row=0, column=0, padx=20, pady=10)
        ttk.Button(algo_frame, text="Run Brute-Force Algorithm", command=self.run_bruteforce).grid(row=0, column=1, padx=20, pady=10)

        output_frame = ttk.LabelFrame(self.root, text="Result")
        output_frame.pack(pady=10, padx=10, fill="x")

        self.result_label = ttk.Label(output_frame, text="Result will appear here", font=("Arial", 12))
        self.result_label.pack(pady=10)

        self.figure, self.ax = plt.subplots(figsize=(8, 4))
        self.canvas = FigureCanvasTkAgg(self.figure, master=self.root)
        self.canvas.get_tk_widget().pack(pady=10)

    def use_random_array(self):
        self.array = [random.randint(-10, 10) for _ in range(10)]
        self.array_entry.delete(0, tk.END)
        self.array_entry.insert(0, ','.join(map(str, self.array)))

    def parse_input(self):
        try:
            self.array = list(map(int, self.array_entry.get().strip().split(',')))
            return True
        except ValueError:
            messagebox.showerror("Input Error", "Please enter valid integers separated by commas.")
            return False

    def plot_array(self, highlight_range=None):
        self.ax.clear()
        bars = self.ax.bar(range(len(self.array)), self.array, color='#81c7f5')

        if highlight_range:
            start, end = highlight_range
            for i in range(start, end + 1):
                bars[i].set_color('#f59563')

        self.ax.set_title("Array Visualization")
        self.ax.set_xlabel("Index")
        self.ax.set_ylabel("Value")
        self.canvas.draw()

    def run_kadane(self):
        if not self.parse_input():
            return

        max_sum = float('-inf')
        current_sum = 0
        start = end = s = 0

        for i in range(len(self.array)):
            current_sum += self.array[i]
            if current_sum > max_sum:
                max_sum = current_sum
                start = s
                end = i
            if current_sum < 0:
                current_sum = 0
                s = i + 1

        self.result_label.config(text=f"Kadane's Max Subarray Sum: {max_sum} (Indices {start}-{end})")
        self.plot_array((start, end))

    def run_bruteforce(self):
        if not self.parse_input():
            return

        max_sum = float('-inf')
        start = end = 0
        n = len(self.array)

        for i in range(n):
            for j in range(i, n):
                current_sum = sum(self.array[i:j + 1])
                if current_sum > max_sum:
                    max_sum = current_sum
                    start, end = i, j

        self.result_label.config(text=f"Brute-Force Max Subarray Sum: {max_sum} (Indices {start}-{end})")
        self.plot_array((start, end))


if __name__ == '__main__':
    root = tk.Tk()
    app = MaxSubarrayVisualizer(root)
    root.mainloop()
