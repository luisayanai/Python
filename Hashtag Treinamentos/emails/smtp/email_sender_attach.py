import smtplib
from email.message import EmailMessage
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.application import MIMEApplication
import imap.email_pswd as email_pswd
import os

def send_email():
    # configurating email (like a python dict)
    msg = MIMEMultipart()  # email multipart
    msg['from'] = 'luisa.yanai@gmail.com'
    msg['to'] = 'alicelsdev@gmail.com'
    msg['subject'] = 'Email com anexos!'
    #msg['cc'] = '' # antes do @, mensagem que aparece na caixa de entrada luisa.yanai@gmail.com (só para organização)
    msg['bcc'] = 'luisa.yanai@usp.br'

    # email body (in thml because we can personalize it - colors, format, etc)

    link_img = 'https://img.freepik.com/vetores-gratis/ola-estilo-comico_53876-26585.jpg?semt=ais_hybrid&w=740&q=80'

    email_body = f'''<p>Boa tarde,</p>
    <p>Usando smtplib para enviar email com imagens e anexoooos</p>
    <br>
    <img src= '{link_img}'>
    <p><strong>Att., Luísa</strong></p>
    '''

    # anexando corpo de html no email
    msg.attach(MIMEText(email_body, 'html'))

    # anexando arquivos (abrir arquivo e anexar na mensagem)
    files_list = os.listdir('anexos') # lista com os arquivos dentro da pasta anexos 
    for file_name in files_list:
        with open(f'anexos/{file_name}', 'rb') as file:
            msg.attach(MIMEApplication(file.read(), Name=f'{file_name}'))

    # conecting to the email server 
    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.starttls() # email cryptography
    server.login(msg['from'], email_pswd.app_pswd)
    server.send_message(msg) # sends email
    server.quit() # closes connection with the server

    print('Email sent!')

send_email()