
# ==========================================
# SMART PYTHON CHATBOT GUI
# ==========================================

import tkinter as tk
from tkinter import scrolledtext
from chatbot import get_response
from datetime import datetime

# ------------------------------
# Main Window
# ------------------------------
root = tk.Tk()

root.title("🤖 Smart Python ChatBot")
root.geometry("900x650")
root.configure(bg="#EAF4FC")
root.resizable(False, False)

# ------------------------------
# Header
# ------------------------------
header = tk.Frame(
    root,
    bg="#007ACC",
    height=70
)

header.pack(fill=tk.X)

title = tk.Label(
    header,
    text="🤖 SMART PYTHON CHATBOT",
    bg="#007ACC",
    fg="white",
    font=("Segoe UI", 22, "bold")
)

title.pack(pady=15)

# ------------------------------
# Date & Time
# ------------------------------
time_label = tk.Label(
    root,
    text=datetime.now().strftime("%d-%m-%Y   %I:%M %p"),
    bg="#EAF4FC",
    fg="gray30",
    font=("Arial",10)
)

time_label.pack(anchor="e", padx=20)

# ------------------------------
# Chat Area
# ------------------------------
chat_area = scrolledtext.ScrolledText(

    root,

    width=90,

    height=18,

    font=("Segoe UI",11),

    bg="white",

    fg="black",

    wrap=tk.WORD

)

chat_area.pack(
    padx=20,
    pady=10,
    fill=tk.BOTH,
    expand=True
)

chat_area.tag_config("user",foreground="blue")

chat_area.tag_config("bot",foreground="green")

chat_area.insert(
    tk.END,
    "🤖 Bot : Welcome to Smart Python ChatBot!\n",
    "bot"
)

chat_area.insert(
    tk.END,
    "🤖 Bot : Type 'help' to see available commands.\n\n",
    "bot"
)

chat_area.config(state=tk.DISABLED)

# ------------------------------
# Bottom Frame
# ------------------------------
bottom = tk.Frame(
    root,
    bg="#EAF4FC"
)

bottom.pack(
    side=tk.BOTTOM,
    fill=tk.X,
    padx=10,
    pady=10
)

user_entry = tk.Entry(
    bottom,
    width=70,
    font=("Segoe UI", 14)
)

user_entry.pack(
    side=tk.LEFT,
    padx=10,
    pady=10,
    fill=tk.X,
    expand=True
)
# ------------------------------
# Send Message Function
# ------------------------------
def send_message():

    message = user_entry.get().strip()

    if message == "":
        return

    # Enable chat area
    chat_area.config(state=tk.NORMAL)

    # Show User Message
    chat_area.insert(
        tk.END,
        f"\n👤 You : {message}\n",
        "user"
    )

    # Get Bot Response
    reply = get_response(message)

    # Show Bot Response
    chat_area.insert(
        tk.END,
        f"🤖 Bot : {reply}\n",
        "bot"
    )

    # Disable Editing
    chat_area.config(state=tk.DISABLED)

    # Auto Scroll
    chat_area.see(tk.END)

    # Clear Entry Box
    user_entry.delete(0, tk.END)


# ------------------------------
# Enter Key Support
# ------------------------------
def enter_key(event):
    send_message()


user_entry.bind("<Return>", enter_key)


# ------------------------------
# Send Button
# ------------------------------
send_btn = tk.Button(

    bottom,

    text="📤 Send",

    font=("Segoe UI",12,"bold"),

    bg="#007ACC",

    fg="white",

    padx=20,

    command=send_message

)

send_btn.pack(side=tk.LEFT)


# ------------------------------
# Footer
# ------------------------------
footer = tk.Label(

    root,

    text="Made with ❤️ using Python",

    bg="#EAF4FC",

    fg="gray40",

    font=("Arial",10)

)

footer.pack(pady=10)


# ------------------------------
# Run Application
# ------------------------------
root.mainloop()
