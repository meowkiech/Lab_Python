import re
import tkinter as tk
from tkinter import ttk, messagebox


def find_matches(text, pattern):
    return [match.span() for match in re.finditer(pattern, text)]


class RegexApp:
    def __init__(self, root):
        root.title("Проверка регулярных выражений")
        root.geometry("700x460")
        root.minsize(480, 320)
        panel = ttk.Frame(root, padding=16)
        panel.pack(fill="both", expand=True)

        ttk.Label(panel, text="Регулярное выражение:").pack(anchor="w")
        self.pattern = ttk.Entry(panel)
        self.pattern.pack(fill="x", pady=(4, 12))
        ttk.Label(panel, text="Текст для проверки:").pack(anchor="w")
        self.text = tk.Text(panel, wrap="word")
        self.text.pack(fill="both", expand=True, pady=4)
        self.text.tag_configure("match", background="#ffe36e")

        self.status = ttk.Label(panel, text="Введите текст и выражение.")
        self.status.pack(anchor="w", pady=6)
        ttk.Button(panel, text="Проверить",
                   command=self.check).pack(anchor="e")
        self.pattern.bind("<Return>", lambda event: self.check())

    def check(self):
        text = self.text.get("1.0", "end-1c")
        pattern = self.pattern.get()
        self.text.tag_remove("match", "1.0", tk.END)
        try:
            matches = find_matches(text, pattern)
        except re.error as error:
            self.status.config(text="Некорректное выражение")
            messagebox.showerror("Ошибка", str(error))
            return

        for start, end in matches:
            self.text.tag_add("match", f"1.0+{start}c", f"1.0+{end}c")
        empty = sum(start == end for start, end in matches)
        message = f"Найдено совпадений: {len(matches)}"
        if empty:
            message += f" (нулевой длины: {empty})"
        self.status.config(text=message)


if __name__ == "__main__":
    root = tk.Tk()
    RegexApp(root)
    root.mainloop()
