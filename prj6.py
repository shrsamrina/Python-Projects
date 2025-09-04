# password manager

from cryptography.fernet import Fernet


master_pwd = input("What is the master password?: ")

'''#It’s commented out now because regenerating would overwrite the old key → you’d lose access to old encrypted data.
def write_key():
    key = Fernet.generate_key()
    with open('key.key', 'wb') as key_file:
        key_file.write(key)'''


def load_key():
    file = open('key.key', 'rb')
    key = file.read()
    file.close()
    return key


key = load_key()


def view():
    with open('password.txt', 'r') as f:
        for line in f.readlines():
            data = line.rstrip()
            user, Pw = data.split("|")
            print('User:', user, '| Password:', Pw)


def add():
    name = input('Account name: ')
    pwd = input('Password: ')

    with open('password.txt', 'a') as f:
        f.write(name + "|" + pwd + '\n')


while True:
    mode = input(
        'Would you like to add a new password or view existing one, (view, add, quit?: ').lower()

    if mode == 'view':
        view()
        break

    elif mode == 'add':
        add()

    elif mode == 'quit':
        quit()

    else:
        print('Invalid answer')
        continue
