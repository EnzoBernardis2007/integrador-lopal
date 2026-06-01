import csv
import smtplib
from datetime import datetime
from email.message import EmailMessage

import pywhatkit


def read():
    items = []

    with open("Produtos.csv", "r", encoding="utf-8") as file:
        reader = csv.reader(file, delimiter=";")

        for row in reader:
            items.append(row)

    return items


def html():
    data = read()
    line = f"<tr>\n<th>{data[0][1]}</th><th>{data[0][2]}</th><th>{data[0][4]}</th></tr>\n"
    
    for element in data[1:]:
        if int(element[2]) - int(element[3]) > 0:
            line += f"<tr>\n<td>{element[1]}</td><td>Disponível {int(element[2]) - int(element[3])} deste item</td><td>Apenas por R$ {element[4]}</td></tr>\n"
    
    html = f"""<!DOCTYPE html>
<html lang="pt-BR">
    <head>
        <meta charset="utf-8">
        <title>Relátorio de produtos</title>
        <link rel="stylesheet" type="text/css" href="style.css">
    </header>
<body>
    <main>
        <table>
            {line}
        </table>
    </main>
</body>"""

    with open("produtos.html", "w", encoding="utf-8") as file:
        file.write(html)


def xlsx():
    data = read()

    with open("produtos.xlsx", "w", encoding="utf-8") as file:
        writer = csv.writer(file, delimiter=";")
        writer.writerows(data)


def email():
    SENDER = "bernardisenzo09@gmail.com"
    PASSWORD = "dpkr kcbk ipxx ompv"
    ADDRESSEE = "enzobernardis2007@gmail.com"

    msg = EmailMessage()
    msg["From"] = SENDER
    msg["To"] = ADDRESSEE
    msg["Subject"] = "Relátorio de produtos em Excel"

    msg.set_content("Relatorio de produtos em Excel gerados via Python")

    try:
        with open("produtos.xlsx", "rb") as file:
            data_file = file.read()

            msg.add_attachment(
                data_file,
                maintype="application",
                subtype="vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                filename="produtos.xlsx",
            )
    except Exception as e:
        print(e)

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
            smtp.login(SENDER, PASSWORD)
            smtp.send_message(msg)
    except Exception as e:
        print(e)


def whatsapp():
    pywhatkit.sendwhatmsg(
        "+5519993519754",
        "NOTIFICAÇÃO: Houve uma atualização no estoque. Cheque seu email (enzobernardis2007@gmail.com)",
        datetime.now().hour,
        datetime.now().minute + 1,
    )

html()
xlsx()
email()
whatsapp()