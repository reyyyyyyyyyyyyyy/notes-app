# app.py
import tkinter as tk
from tkinter import filedialog, messagebox
from editor import TextEditor

class NotesApp:
    def __init__(self, root):
        self.editor = TextEditor()
        root.title("My Notes App")
        root.geometry("700x450")
        root.configure(bg="#f7f7f7")

        self.textbox = tk.Text(root, font=("Segoe UI", 14), wrap="word")
        self.textbox.pack(expand=True, fill="both", padx=20, pady=20)

        frame = tk.Frame(root, bg="#f7f7f7")
        frame.pack(pady=(0,20))

        tk.Button(frame, text="Insert Char", command=self.insert_char).pack(side="left", padx=5)
        tk.Button(frame, text="Backspace", command=self.delete_char).pack(side="left", padx=5)
        tk.Button(frame, text="Left", command=self.left).pack(side="left", padx=5)
        tk.Button(frame, text="Right", command=self.right).pack(side="left", padx=5)
        tk.Button(frame, text="Save", command=self.save_file).pack(side="left", padx=5)
        tk.Button(frame, text="Load", command=self.load_file).pack(side="left", padx=5)

    def sync_display(self):
        self.textbox.delete("1.0", tk.END)
        self.textbox.insert(tk.END, self.editor.get_text())

    def insert_char(self):
        # get the character at the current tkinter cursor index
        # we take 1 char before the cursor position if any typed
        pos = self.textbox.index("insert")
        # get character typed (if any) — simplest: read last char in textbox
        current = self.textbox.get("1.0", tk.END)[:-1]
        if current:
            ch = current[-1]
            # Insert to editor and re-render
            self.editor.insert(ch)
            self.sync_display()

    def delete_char(self):
        self.editor.delete()
        self.sync_display()

    def left(self):
        self.editor.move_left()
        self.sync_display()

    def right(self):
        self.editor.move_right()
        self.sync_display()

    def save_file(self):
        data = self.editor.get_text()
        file = filedialog.asksaveasfilename(defaultextension=".txt")
        if file:
            with open(file, "w", encoding="utf-8") as f:
                f.write(data)
            messagebox.showinfo("Saved", "Saved successfully!")

    def load_file(self):
        file = filedialog.askopenfilename()
        if file:
            with open(file, "r", encoding="utf-8") as f:
                text = f.read()
            # clear editor and insert each char
            self.editor = TextEditor()
            for ch in text:
                self.editor.insert(ch)
            self.sync_display()

if __name__ == "__main__":
    root = tk.Tk()
    app = NotesApp(root)
    root.mainloop()
