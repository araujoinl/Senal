#!/usr/bin/env python3
"""Envía el briefing de Señal usando la API HTTPS de Resend.

Uso:
    python send_email.py "<asunto>" <ruta_html> [destinatario]

Variables de entorno (configuradas en el environment de la routine):
    RESEND_API_KEY  -> tu API key de resend.com (obligatoria)
    MAIL_FROM       -> remitente (opcional; por defecto "Señal <onboarding@resend.dev>")
    MAIL_TO         -> destinatario por defecto (opcional; por defecto araujo.inl@gmail.com)

Nota: con la cuenta gratuita de Resend sin dominio propio, el remitente
onboarding@resend.dev solo puede enviar a la dirección con la que te registraste.
Regístrate en Resend con araujo.inl@gmail.com para que el envío a ti mismo funcione.
"""
import os
import sys
import json
import urllib.request
import urllib.error


def main():
    if len(sys.argv) < 3:
        print("Uso: python send_email.py '<asunto>' <ruta_html> [destinatario]")
        sys.exit(1)

    subject = sys.argv[1]
    html_path = sys.argv[2]
    to_addr = sys.argv[3] if len(sys.argv) > 3 else os.environ.get("MAIL_TO", "araujo.inl@gmail.com")

    api_key = os.environ.get("RESEND_API_KEY")
    if not api_key:
        print("ERROR: falta la variable de entorno RESEND_API_KEY.")
        sys.exit(1)
    sender = os.environ.get("MAIL_FROM", "Señal <onboarding@resend.dev>")

    with open(html_path, "r", encoding="utf-8") as f:
        html = f.read()

    payload = json.dumps({
        "from": sender,
        "to": [to_addr],
        "subject": subject,
        "html": html,
    }).encode("utf-8")

    req = urllib.request.Request(
        "https://api.resend.com/emails",
        data=payload,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "Accept": "application/json",
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                          "AppleWebKit/537.36 (KHTML, like Gecko) "
                          "Chrome/124.0.0.0 Safari/537.36",
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            body = resp.read().decode("utf-8")
            print(f"Enviado a {to_addr}: {subject}")
            print("Respuesta Resend:", body)
    except urllib.error.HTTPError as e:
        print("ERROR HTTP de Resend:", e.code, e.read().decode("utf-8"))
        sys.exit(1)
    except Exception as e:
        print("ERROR enviando:", repr(e))
        sys.exit(1)


if __name__ == "__main__":
    main()
