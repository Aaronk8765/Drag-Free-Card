import tkinter as tk
from tkinter import ttk

class CardReorderer:
    def __init__(self, root):
        self.root = root
        root.title("Drag-Free Card Reorderer")
        root.geometry("620x470")
        self.items = ["Prepare project brief", "Review requirements", "Create first draft",
                      "Check accessibility", "Publish final version"]
        self.selected = 0
        self.build()
        self.refresh()

    def build(self):
        frame = ttk.Frame(self.root, padding=24)
        frame.pack(fill="both", expand=True)
        ttk.Label(frame, text="Drag-Free Card Reorderer",
                  font=("Segoe UI", 17, "bold")).pack(anchor="w")
        ttk.Label(frame, text="Select a card, then use the arrow buttons to change its position.",
                  wraplength=560).pack(anchor="w", pady=(6, 16))
        self.list_frame = ttk.Frame(frame)
        self.list_frame.pack(fill="both", expand=True)
        controls = ttk.Frame(frame)
        controls.pack(fill="x", pady=14)
        self.up_btn = ttk.Button(controls, text="↑ Move up", command=lambda: self.move(-1))
        self.up_btn.pack(side="left", padx=(0, 8))
        self.down_btn = ttk.Button(controls, text="↓ Move down", command=lambda: self.move(1))
        self.down_btn.pack(side="left")
        self.position = tk.StringVar()
        ttk.Label(frame, textvariable=self.position, font=("Segoe UI", 11, "bold")).pack(anchor="w")
        ttk.Button(frame, text="Reset order", command=self.reset).pack(anchor="w", pady=(12, 0))

    def refresh(self):
        for child in self.list_frame.winfo_children():
            child.destroy()
        self.cards = []
        for index, item in enumerate(self.items):
            card = tk.Button(self.list_frame, text=f"{index + 1}.  {item}",
                             anchor="w", padx=12, pady=9,
                             relief="solid" if index == self.selected else "ridge",
                             bd=2 if index == self.selected else 1,
                             bg="#dcecff" if index == self.selected else "#f5f6f8",
                             command=lambda i=index: self.select(i))
            card.pack(fill="x", pady=4)
            self.cards.append(card)
        self.position.set(f"Selected position: {self.selected + 1} of {len(self.items)}")
        self.up_btn.configure(state="normal" if self.selected > 0 else "disabled")
        self.down_btn.configure(state="normal" if self.selected < len(self.items) - 1 else "disabled")

    def select(self, index):
        self.selected = index
        self.refresh()

    def move(self, direction):
        new_index = self.selected + direction
        if 0 <= new_index < len(self.items):
            self.items[self.selected], self.items[new_index] = self.items[new_index], self.items[self.selected]
            self.selected = new_index
            self.refresh()

    def reset(self):
        self.items = ["Prepare project brief", "Review requirements", "Create first draft",
                      "Check accessibility", "Publish final version"]
        self.selected = 0
        self.refresh()

if __name__ == "__main__":
    root = tk.Tk()
    CardReorderer(root)
    root.mainloop()
