import tkinter as tk
from tkinter import scrolledtext, messagebox
from src.engine import ModerationEngine

class ChatApp:
    def __init__(self, root):
        self.root = root
        self.root.title("NLP Güvenli Sohbet Filtresi")
        self.root.geometry("400x500")

        self.engine = ModerationEngine("data/kufurler.txt")

        # Arayüz Elemanları
        self.chat_display = scrolledtext.ScrolledText(root, state='disabled', wrap=tk.WORD)
        self.chat_display.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

        self.input_frame = tk.Frame(root)
        self.input_frame.pack(padx=10, pady=10, fill=tk.X)

        self.msg_entry = tk.Entry(self.input_frame)
        self.msg_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        self.msg_entry.bind("<Return>", lambda event: self.send_message())

        self.send_button = tk.Button(self.input_frame, text="Gönder", command=self.send_message)
        self.send_button.pack(side=tk.RIGHT)

    def send_message(self):
        msg = self.msg_entry.get()
        if not msg.strip(): return

        # Moderasyon Kontrolü
        result = self.engine.predict(msg)

        if result['is_toxic']:
            messagebox.showwarning("UYARI", f"Mesaj Engellendi!\nNeden: {result['reason']}")
            self.msg_entry.delete(0, tk.END)
        else:
            self.update_chat("Siz", msg)
            self.msg_entry.delete(0, tk.END)

    def update_chat(self, sender, message):
        self.chat_display.configure(state='normal')
        self.chat_display.insert(tk.END, f"{sender}: {message}\n")
        self.chat_display.configure(state='disabled')
        self.chat_display.see(tk.END)

if __name__ == "__main__":
    root = tk.Tk()
    app = ChatApp(root)
    root.mainloop()
