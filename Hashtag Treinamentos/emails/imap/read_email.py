from imap_tools import MailBox, AND
from email_pswd import app_pswd

# create connection with email
user = 'luisa.yanai@gmail.com'
password = app_pswd

my_email = MailBox('imap.gmail.com').login(user, password) # imap server
my_email.folder.set('[Gmail]/E-mails enviados')
 

emails_list = my_email.fetch(AND(from_='luisa.yanai@gmail.com', to='alicelsdev@gmail.com')) # not an actual list, but a generator
count = 0
for i, email in emails_list:
    print(email.subject)
    print(email.text)
    print(email.html)
    for attach in email.attachments:
        with open(f'Email {i+1} - {attach.filename}', 'wb') as file:
            file.write(attach.payload)
        print('Attachment: ', attach.filename)

