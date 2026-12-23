
employee_emails = ["Rahul@gmail.com", "Sneha@yahoo.com", "amit@GMAIL.COM", "joy@outlook.com"]

word = "gmail"
employes_emails_corrected = [email.lower() for email in employee_emails if word in email.lower()]
print(employes_emails_corrected)