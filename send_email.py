#!/usr/bin/env python3
"""Envía el briefing de Señal por Gmail SMTP.

Uso:
    python send_email.py "<asunto>" <ruta_html> [destinatario]

Requiere dos variables de entorno (configuradas en el environment de la routine):
    GMAIL_USER          -> tu correo Gmail (ej. araujo.inl@gmail.com)
    GMAIL_APP_PASSWORD  -> contraseña de aplicación de Gmail (NO tu contraseña normal)
"""
import os
import ssl
import sys
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText


def main():
    if len(sys.argv) < 3:
        print("Uso: python send_email.py '<asunto>' <ruta_html> [destinatario]")
        sys.exit(1)

    subject = sys.argv[1]
    html_path = sys.argv[2]
    to_addr = sys.argv[3] if len(sys.argv) > 3 else "araujo.inl@gmail.com"

    user = os.environ.get("GMAIL_USER")
    password = os.environ.get("GMAIL_APP_PASSWORD")
    if not user or not password:
        print("ERROR: faltan las variables de entorno GMAIL_USER y/o GMAIL_APP_PASSWORD.")
        sys.exit(1)

    with open(html_path, "r", encoding="utf-8") as f:
        html = f.read()

    msg = MIMEMultipart("alternative")
    msg["Subject"] = subject
    msg["From"] = user
    msg["To"] = to_addr
    msg.attach(MIMEText("Abre este correo en una vista compatible con HTML.", "plain", "utf-8"))
    msg.attach(MIMEText(html, "html", "utf-8"))

    context = ssl.create_default_context()
    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls(context=context)
        server.login(user, password)
        server.sendmail(user, [to_addr], msg.as_string())

    print(f"Enviado a {to_addr}: {subject}")


if __name__ == "__main__":
    main()
