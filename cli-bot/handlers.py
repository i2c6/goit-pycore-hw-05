import functools


def input_error(func):
    """User input error handler."""
    @functools.wraps(func)
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError:
            return 'Give me name and phone please.'
        except KeyError:
            return 'Contact not found.'
        except IndexError:
            return 'Enter the argument for the command.'
    return inner


def parse(user_input):
    if not user_input.strip():
        return '', []
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, args


@input_error
def add(args, contacts):
    """Adds a pair name:phone to contacts."""
    name, phone = args
    contacts[name] = phone
    return 'Contact added.'


@input_error
def change(args, contacts):
    name, phone = args
    if name in contacts:
        contacts[name] = phone
        return 'Contact updated.'
    raise KeyError


@input_error
def get_phone(args, contacts):
    name = args[0]
    return f'{name}: {contacts[name]}'


@input_error
def get_all(contacts):
    if not contacts:
        return 'Contact list is empty.'
    return '\n'.join([f'{n}: {p}' for n, p in contacts.items()])