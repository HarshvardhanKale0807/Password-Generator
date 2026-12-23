
import customtkinter as ctk
import secrets
import string
import pyperclip

# Appearance settings
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class PasswordGenerator:

    def __init__(self, root):
        self.root = root
        self.root.title("Password Generator")
        self.root.geometry("500x650")
        self.root.resizable(False, False)

        self.create_widgets()

    def create_widgets(self):

        # Main heading
        title = ctk.CTkLabel(
            self.root,
            text="PASSWORD GENERATOR",
            font=("Arial", 25, "bold")
        )
        title.pack(pady=25)

        subtitle = ctk.CTkLabel(
            self.root,
            text="Create a strong and secure password",
            font=("Arial", 14)
        )
        subtitle.pack(pady=5)

        # Password length
        length_label = ctk.CTkLabel(
            self.root,
            text="Password Length",
            font=("Arial", 16, "bold")
        )
        length_label.pack(pady=(25, 5))

        self.length_var = ctk.StringVar(value="12")

        self.length_entry = ctk.CTkEntry(
            self.root,
            textvariable=self.length_var,
            width=200,
            height=35,
            justify="center"
        )
        self.length_entry.pack(pady=5)

        # Character options
        self.uppercase_var = ctk.BooleanVar(value=True)
        self.lowercase_var = ctk.BooleanVar(value=True)
        self.numbers_var = ctk.BooleanVar(value=True)
        self.symbols_var = ctk.BooleanVar(value=True)

        options_label = ctk.CTkLabel(
            self.root,
            text="Select Character Types",
            font=("Arial", 16, "bold")
        )
        options_label.pack(pady=(20, 10))

        self.create_checkbox("Uppercase Letters (A-Z)", self.uppercase_var)
        self.create_checkbox("Lowercase Letters (a-z)", self.lowercase_var)
        self.create_checkbox("Numbers (0-9)", self.numbers_var)
        self.create_checkbox("Special Symbols (!@#$)", self.symbols_var)

        # Generate button
        generate_button = ctk.CTkButton(
            self.root,
            text="Generate Password",
            command=self.generate_password,
            width=220,
            height=45,
            font=("Arial", 15, "bold")
        )
        generate_button.pack(pady=25)

        # Password output
        self.password_entry = ctk.CTkEntry(
            self.root,
            width=350,
            height=40,
            justify="center",
            font=("Arial", 15)
        )
        self.password_entry.pack(pady=5)

        # Copy button
        copy_button = ctk.CTkButton(
            self.root,
            text="Copy Password",
            command=self.copy_password,
            width=180
        )
        copy_button.pack(pady=15)

        # Status message
        self.status_label = ctk.CTkLabel(
            self.root,
            text="Ready to generate your password",
            font=("Arial", 12)
        )
        self.status_label.pack(pady=10)

    def create_checkbox(self, text, variable):

        checkbox = ctk.CTkCheckBox(
            self.root,
            text=text,
            variable=variable,
            font=("Arial", 14)
        )
        checkbox.pack(anchor="w", padx=110, pady=6)

    def generate_password(self):

        try:
            length = int(self.length_var.get())

            if length < 8 or length > 50:
                self.status_label.configure(
                    text="Length must be between 8 and 50",
                    text_color="red"
                )
                return

            characters = ""
            required_characters = []

            if self.uppercase_var.get():
                characters += string.ascii_uppercase
                required_characters.append(
                    secrets.choice(string.ascii_uppercase)
                )

            if self.lowercase_var.get():
                characters += string.ascii_lowercase
                required_characters.append(
                    secrets.choice(string.ascii_lowercase)
                )

            if self.numbers_var.get():
                characters += string.digits
                required_characters.append(
                    secrets.choice(string.digits)
                )

            if self.symbols_var.get():
                characters += string.punctuation
                required_characters.append(
                    secrets.choice(string.punctuation)
                )

            if not characters:
                self.status_label.configure(
                    text="Select at least one character type",
                    text_color="red"
                )
                return

            if len(required_characters) > length:
                self.status_label.configure(
                    text="Password length is too short for selected options",
                    text_color="red"
                )
                return

            remaining = [
                secrets.choice(characters)
                for _ in range(length - len(required_characters))
            ]

            password_list = required_characters + remaining
            secrets.SystemRandom().shuffle(password_list)

            password = "".join(password_list)

            self.password_entry.delete(0, "end")
            self.password_entry.insert(0, password)

            self.status_label.configure(
                text="Strong password generated successfully!",
                text_color="green"
            )

        except ValueError:
            self.status_label.configure(
                text="Please enter a valid number",
                text_color="red"
            )

    def copy_password(self):

        password = self.password_entry.get()

        if password:
            try:
                pyperclip.copy(password)
                self.status_label.configure(
                    text="Password copied to clipboard!",
                    text_color="green"
                )
            except pyperclip.PyperclipException:
                self.status_label.configure(
                    text="Clipboard copy failed",
                    text_color="red"
                )
        else:
            self.status_label.configure(
                text="Generate a password first",
                text_color="red"
            )


# Run application
if __name__ == "__main__":
    root = ctk.CTk()
    app = PasswordGenerator(root)
    root.mainloop()
