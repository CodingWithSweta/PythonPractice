emails = ["sweta@gmail.com","shubham@yahoo.com"]
domains = [mail[mail.find("@")+1:] for mail in emails]
print(domains)