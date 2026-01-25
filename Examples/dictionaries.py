contacts = {
    'bob':'bob@gmail.com',
    'alice':'alice@gmail.com',
    'james':'james@gmail.com'
}
print(contacts)

print(contacts['alice'])

for name in contacts.keys():
    print(name)
    
for email in contacts.values():
    print(email)

for name, email in contacts.items():
    print(f'{name}: {email}')