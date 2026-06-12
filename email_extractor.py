import re,csv
filename=input('Enter text file name: ')
try:
    with open(filename,'r',encoding='utf-8') as f:
        content=f.read()
    emails=re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}',content)
    unique=sorted(set(emails))
    with open('emails.csv','w',newline='',encoding='utf-8') as f:
        w=csv.writer(f); w.writerow(['Email Address'])
        for e in unique: w.writerow([e])
    print('Total Emails Found:',len(emails))
    print('Unique Emails Found:',len(unique))
except FileNotFoundError:
    print('File not found.')
