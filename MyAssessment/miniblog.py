import tkinter as tk
from tkinter import messagebox, filedialog
import os

# Define a Post class
class Post:
    def __init__(self, username, title, content):
        self.username = username.strip().replace(" ", "_")
        self.title = title.strip().replace(" ", "_")
        self.content = content.strip()

    def get_filename(self):
        return f"{self.username}_{self.title}.txt"

    def save_to_file(self):
        filename = self.get_filename()
        try:
            with open(filename, 'w', encoding='utf-8') as file:
                file.write(f"Author: {self.username}\n")
                file.write(f"Title: {self.title}\n\n")
                file.write(self.content)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save file: {str(e)}")


# Main GUI App Class
class MiniBlogApp:
    def __init__(self, root):
        self.root = root
        self.root.title("MiniBlog App")

        # UI Elements
        tk.Label(root, text="Username:").grid(row=0, column=0, sticky="e")
        self.username_entry = tk.Entry(root)
        self.username_entry.grid(row=0, column=1)

        tk.Label(root, text="Post Title:").grid(row=1, column=0, sticky="e")
        self.title_entry = tk.Entry(root)
        self.title_entry.grid(row=1, column=1)

        tk.Label(root, text="Content:").grid(row=2, column=0, sticky="ne")

        # Text widget inside a Frame with scrollbar
        content_frame = tk.Frame(root)
        content_frame.grid(row=2, column=1)

        self.content_text = tk.Text(content_frame, height=10, width=40, wrap=tk.WORD)
        self.content_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        scrollbar = tk.Scrollbar(content_frame, command=self.content_text.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.content_text.config(yscrollcommand=scrollbar.set)

        # Save and Reset Buttons
        button_frame = tk.Frame(root)
        button_frame.grid(row=3, column=1, pady=5, sticky="e")

        tk.Button(button_frame, text="Save Post", command=self.save_post).pack(side=tk.LEFT, padx=5)
        tk.Button(button_frame, text="Reset", command=self.clear_inputs).pack(side=tk.LEFT)

        tk.Label(root, text="View Saved Posts:").grid(row=4, column=0)
        self.post_listbox = tk.Listbox(root, width=40)
        self.post_listbox.grid(row=4, column=1)
        self.post_listbox.bind("<<ListboxSelect>>", self.load_selected_post)

        self.load_saved_posts()

    def save_post(self):
        username = self.username_entry.get()
        title = self.title_entry.get()
        content = self.content_text.get("1.0", tk.END)

        if not username or not title or not content.strip():
            messagebox.showwarning("Warning", "All fields are required.")
            return

        post = Post(username, title, content)
        post.save_to_file()
        messagebox.showinfo("Success", f"Post saved as '{post.get_filename()}'")

        self.load_saved_posts()
        self.clear_inputs()

    def load_saved_posts(self):
        self.post_listbox.delete(0, tk.END)
        for file in os.listdir():
            if file.endswith(".txt") and "_" in file:
                self.post_listbox.insert(tk.END, file)

    def load_selected_post(self, event):
        selected = self.post_listbox.curselection()
        if not selected:
            return

        filename = self.post_listbox.get(selected[0])
        try:
            with open(filename, 'r', encoding='utf-8') as file:
                content = file.read()
            self.display_post(content)
        except FileNotFoundError:
            messagebox.showerror("Error", f"File '{filename}' not found.")

    def display_post(self, content):
        self.content_text.delete("1.0", tk.END)
        self.content_text.insert(tk.END, content)

    def clear_inputs(self):
        self.username_entry.delete(0, tk.END)
        self.title_entry.delete(0, tk.END)
        self.content_text.delete("1.0", tk.END)


# Run the App
if __name__ == "__main__":
    root = tk.Tk()
    app = MiniBlogApp(root)
    root.mainloop()
