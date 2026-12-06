import os
import tkinter as tk

try:
    from PIL import Image, ImageTk
except ImportError:
    Image = None
    ImageTk = None


root = tk.Tk()
root.geometry("500x500")
root.title("AUTO FILE RENAMER TOOL")

userpath = tk.StringVar()
userpre = tk.StringVar()
usersuf = tk.StringVar()
usernum = tk.StringVar(value="0")


def on_click():
    try:
        folder = os.path.abspath(os.path.expanduser(userpath.get().strip()))
        if not folder:
            raise ValueError("Please enter a folder path.")
        if not os.path.isdir(folder):
            raise NotADirectoryError(f"The folder does not exist: {folder}")

        prefix = userpre.get().strip()
        suffix = usersuf.get().strip()
        start_number = int(usernum.get().strip())

        # Only regular files are renamed; subdirectories are left untouched.
        with os.scandir(folder) as entries:
            files = sorted(
                (entry for entry in entries if entry.is_file(follow_symlinks=False)),
                key=lambda entry: entry.name.casefold()
            )

        if not files:
            success_label.config(
                text="No files found in the selected folder.",
                fg="white",
                bg="#555555"
            )
            return

        existing_names = set(os.listdir(folder))
        planned_names = set()
        rename_plan = []

        for offset, entry in enumerate(files):
            original_name, extension = os.path.splitext(entry.name)
            new_name = f"{start_number + offset}-{prefix}-{original_name}-{suffix}{extension}"
            normalized_name = new_name.casefold()

            if normalized_name in planned_names:
                raise FileExistsError(f"Two files would receive the same name: {new_name}")
            planned_names.add(normalized_name)

            if new_name != entry.name and new_name in existing_names:
                raise FileExistsError(f"A file or folder already uses this name: {new_name}")

            rename_plan.append((entry.path, os.path.join(folder, new_name)))

        for source, destination in rename_plan:
            if source != destination:
                os.rename(source, destination)

        success_label.config(
            text=f"Successfully renamed {len(rename_plan)} file(s).",
            fg="white",
            bg="green"
        )

    except Exception as exc:
        success_label.config(
            text=f"Error: {exc}",
            fg="white",
            bg="red",
            wraplength=400
        )


def on_clear():
    userpath.set("")
    userpre.set("")
    usersuf.set("")
    usernum.set("0")
    success_label.config(text="", bg="lightblue")


frame = tk.Frame(root, bg="lightblue", padx=20, pady=20)
frame.place(relx=0.5, rely=0.5, anchor="center")

# Load the optional header image relative to this script, never from a
# machine-specific absolute path. The app still works when the image is absent.
if Image is not None and ImageTk is not None:
    image_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "images.jpg")
    if os.path.isfile(image_path):
        try:
            with Image.open(image_path) as source_image:
                header_image = ImageTk.PhotoImage(source_image.resize((100, 100)))
            image_label = tk.Label(frame, image=header_image, bg="lightblue")
            image_label.image = header_image
            image_label.grid(row=0, column=0, columnspan=2, pady=10)
        except Exception:
            pass

heading_row = 1 if Image is not None and ImageTk is not None and os.path.isfile(
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "images.jpg")
) else 0

heading = tk.Label(
    frame,
    text="-- Please Enter the Details Below --",
    bg="lightblue",
    font=("Arial", 12, "bold")
)
heading.grid(row=heading_row, column=0, columnspan=2, pady=10)

fields = [
    ("Path:", userpath),
    ("Prefix:", userpre),
    ("Suffix:", usersuf),
    ("Start Number:", usernum),
]

for row, (label_text, variable) in enumerate(fields, start=heading_row + 1):
    tk.Label(frame, text=label_text, bg="lightblue").grid(
        row=row, column=0, sticky="e", pady=5
    )
    tk.Entry(frame, textvariable=variable, width=30).grid(
        row=row, column=1, pady=5
    )

button_row = heading_row + 1 + len(fields)
tk.Button(
    frame, text="Submit", bg="green", fg="white", command=on_click
).grid(row=button_row, column=0, pady=10)
tk.Button(
    frame, text="Clear", bg="red", fg="white", command=on_clear
).grid(row=button_row, column=1, pady=10)

success_label = tk.Label(
    frame,
    text="",
    bg="lightblue",
    font=("Arial", 10, "bold"),
    wraplength=400
)
success_label.grid(
    row=button_row + 1, column=0, columnspan=2, pady=10
)

root.mainloop()
