import win32com.client as win32
import os

# connects with the outlook app
outlook = win32.Dispatch("outlook.application") # at windows, the Office apps are called "<app>.application"

email = outlook.CreateItem(0) # creates an email on outlook (0 index)

# email configurations
email.To = "alicelsdev@gmail.com"
email.Cc = "luisa.yanai+copia@gmail.com"
#email.Bcc = "pythonimpressionador+oculto@gmail.com"
email.Subject = "Email enviado pelo Outlook"

# email.Body = "Texto do email" # here the body is all text
email.HTMLBody = """<p>Good Evening, my good old friend!</p>
<p>Best regards,</p>
<p>Luísa</p>
<img src='https://upload.wikimedia.org/wikipedia/commons/2/2a/Croissant-Petr_Kratochvil.jpg'
width=200>"""

# attachments
code_path = os.getcwd() # path of this code (enviar_email_outlook.py)
arquivo_anexar = "anexos/download.jpeg"
file_list = os.listdir("attachments")

for file in file_list:
    attachment_path = os.path.join(code_path, "attachments", file)
    email.Attachments.Add(attachment_path)

email.Send() # sends email