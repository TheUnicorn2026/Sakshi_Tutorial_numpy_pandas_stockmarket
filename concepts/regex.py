import re

text= input("Enter text with mail Id  and phone no. in it:")

mail= re.search(r'\w+@\w+\.\w+',text)
phone= re.search(r' \d{10}$',text)
inter_phone = re.search(r'\+\d{10}$',text)

if mail and phone:
    print(mail.group())
    print(phone.group())

elif inter_phone:
    print(inter_phone.group())

else:
    print("mail and phone is icorrect")