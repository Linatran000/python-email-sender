
import os
import ssl
import smtplib
import mimetypes
import threading
import tkinter as tk

from tkinter import ttk, filedialog, messagebox
from email.message import EmailMessage


SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 465


def choose_file():
    path = filedialog.askopenfilename(
        title="Chon file dinh kem"
    )

    if path:
        attachment_path.set(path)


def build_message(sender, recipient, subject, body, file_path):
    msg = EmailMessage()

    msg["From"] = sender
    msg["To"] = recipient
    msg["Subject"] = subject

    msg.set_content(body)

    if file_path:
        mime_type, encoding = mimetypes.guess_type(file_path)

        if mime_type is None or encoding is not None:
            mime_type = "application/octet-stream"

        maintype, subtype = mime_type.split("/", 1)

        with open(file_path, "rb") as file:
            msg.add_attachment(
                file.read(),
                maintype=maintype,
                subtype=subtype,
                filename=os.path.basename(file_path)
            )

    return msg


def send_email(sender, password, recipient, subject, body, file_path):
    msg = build_message(
        sender, recipient, subject, body, file_path
    )

    context = ssl.create_default_context()

    with smtplib.SMTP_SSL(
        SMTP_SERVER,
        SMTP_PORT,
        context=context,
        timeout=30
    ) as server:

        server.login(sender, password)
        server.send_message(msg)


def send_worker(data):
    try:
        send_email(*data)

        root.after(
            0,
            lambda: send_result(True, "Gui email thanh cong!")
        )

    except Exception as error:
        root.after(
            0,
            lambda err=str(error): send_result(False, err)
        )


def send_result(success, message):
    send_button.config(state="normal")

    if success:
        status_label.config(
            text="Trang thai: Gui thanh cong",
            foreground="green"
        )
        messagebox.showinfo("Thanh cong", message)

    else:
        status_label.config(
            text="Trang thai: Gui that bai",
            foreground="red"
        )
        messagebox.showerror("Loi gui email", message)


def start_sending():
    sender = sender_entry.get().strip()
    password = password_entry.get().strip().replace(" ", "")
    recipient = recipient_entry.get().strip()
    subject = subject_entry.get().strip()
    body = body_text.get("1.0", tk.END).strip()
    file_path = attachment_path.get()

    if not sender or not password or not recipient:
        messagebox.showwarning(
            "Thieu thong tin",
            "Vui long nhap email nguoi gui, App Password va nguoi nhan."
        )
        return

    if not body:
        messagebox.showwarning(
            "Thieu noi dung",
            "Vui long nhap noi dung email."
        )
        return

    data = (
        sender, password, recipient,
        subject, body, file_path
    )

    send_button.config(state="disabled")
    status_label.config(
        text="Trang thai: Dang gui email...",
        foreground="blue"
    )

    threading.Thread(
        target=send_worker,
        args=(data,),
        daemon=True
    ).start()


# Main GUI
root = tk.Tk()
root.title("SMTP Email Sender")
root.geometry("650x650")
root.resizable(False, False)

main_frame = ttk.Frame(root, padding=15)
main_frame.pack(fill="both", expand=True)

ttk.Label(
    main_frame,
    text="CHUONG TRINH GUI EMAIL",
    font=("Arial", 16, "bold")
).pack(pady=10)


def create_field(parent, label_text, show=None):
    ttk.Label(parent, text=label_text).pack(anchor="w", pady=(8, 3))

    entry = ttk.Entry(parent, width=75, show=show)
    entry.pack(fill="x")

    return entry


sender_entry = create_field(
    main_frame, "Email nguoi gui:"
)

password_entry = create_field(
    main_frame, "Gmail App Password:", show="*"
)

recipient_entry = create_field(
    main_frame, "Email nguoi nhan:"
)

subject_entry = create_field(
    main_frame, "Tieu de:"
)

ttk.Label(
    main_frame,
    text="Noi dung email:"
).pack(anchor="w", pady=(8, 3))

body_text = tk.Text(
    main_frame,
    height=10,
    width=75,
    font=("Arial", 10)
)
body_text.pack(fill="x")

attachment_path = tk.StringVar()

ttk.Label(
    main_frame,
    text="File dinh kem:"
).pack(anchor="w", pady=(8, 3))

attachment_frame = ttk.Frame(main_frame)
attachment_frame.pack(fill="x")

ttk.Entry(
    attachment_frame,
    textvariable=attachment_path,
    state="readonly"
).pack(side="left", fill="x", expand=True)

ttk.Button(
    attachment_frame,
    text="Chon file",
    command=choose_file
).pack(side="right", padx=(5, 0))

send_button = ttk.Button(
    main_frame,
    text="GUI EMAIL",
    command=start_sending
)
send_button.pack(pady=20)

status_label = ttk.Label(
    main_frame,
    text="Trang thai: San sang",
    foreground="blue"
)
status_label.pack()

root.mainloop()
