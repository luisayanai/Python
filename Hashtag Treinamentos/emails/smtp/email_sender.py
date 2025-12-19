import smtplib
from email.message import EmailMessage
import imap.email_pswd as email_pswd

def send_email():
    # configurating email (like a python dict)
    msg = EmailMessage()
    msg['from'] = 'luisa.yanai@gmail.com'
    msg['to'] = 'alicelsdev@gmail.com'
    msg['subject'] = 'Assunto genérico'
    #msg['cc'] = '' # antes do @, mensagem que aparece na caixa de entrada luisa.yanai@gmail.com (só para organização)
    #msg['bcc'] = 'yyanai@gmail.com; luisa.yanai@usp.br'

    # email body (in thml because we can personalize it - colors, format, etc)

    link_img = 'https://petsi.each.usp.br/wp-content/uploads/2025/02/images.png'

    email_body = f'''<p>Boa tarde,</p>
    <p>Usando smtplib</p>
    <br>
    <img src= '{link_img}'>
    <p><strong>Att., Luísa</strong></p>
    '''
    email_body = email_body.encode('utf-8') # to allow special characters 

    # anexando corpo de html no email
    msg.add_header('Content-Type', 'text/html') #telling the email server the content type
    msg.set_payload(email_body)

    # conecting to the email server 
    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.starttls() # email cryptography
    server.login(msg['from'], email_pswd.app_pswd)
    server.send_message(msg) # sends email
    server.quit() # closes connection with the server

    print('Email sent!')

send_email()