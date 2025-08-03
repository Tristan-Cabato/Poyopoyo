import customtkinter
from pytube import YouTube

# System Settings
customtkinter.set_appearance_mode("System")
customtkinter.set_default_color_theme("blue")

# Application frame
app = customtkinter.CTk()
app.geometry("720x480")
app.title("Durisekai")

# UI
title = customtkinter.CTkLabel(app, text="Start", text_color="green")
title.pack(padx=50, pady=170)

email = customtkinter.CTkLabel(app, text="Email", text_color="green")
emailBox = customtkinter.CTkEntry(app, width=350, height=40)
email.pack()
emailBox.pack()

# Execution
app.mainloop()