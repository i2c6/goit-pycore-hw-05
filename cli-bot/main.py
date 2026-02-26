from handlers import *


def main():
    contacts = {}
    commands = {
        'hello': lambda args, contacts: 'How can I help you?',
        'add': add,
        'change': change,
        'phone': get_phone,
        'all': lambda args, contacts: get_all(contacts)
    }
    
    print('Welcome to the assistant bot!')
        
    while True:
        user_input = input('Enter a command: ')
        cmd, *args = parse(user_input)

        if cmd in ['close', 'exit']:
            print('Good bye!')
            break

        handler = commands.get(cmd)
        if handler:
            print(handler(*args, contacts))
        else:
            print('Invalid command.')
    

if __name__ == '__main__':
    main()