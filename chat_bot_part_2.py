def input_error(func):
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)

        except KeyError:
            return "Contact not found."

        except ValueError:
            return "Give me name and phone please."

        except IndexError:
            return "Enter user name."

    return inner


def parse_input(user_input):
    cmd, *args = user_input.split()
    return cmd.lower(), args


@input_error
def hello(args):
    if args:
        return "Invalid command."
    return "How can I help you?"


@input_error
def add_contact(args, contacts):
    name, phone = args
    contacts[name] = phone
    return "Contact added."


@input_error
def change_contact(args, contacts):
    name, phone = args

    contacts[name]

    contacts[name] = phone
    return "Contact updated."


@input_error
def show_phone(args, contacts):
    if len(args) > 1:
        return "Invalid command. Use: phone username"

    name = args[0]
    return contacts[name]


@input_error
def show_all(args, contacts):
    if args:
        return "Invalid command."

    if not contacts:
        return "No contacts saved."

    result = []

    for name, phone in contacts.items():
        result.append(f"{name}: {phone}")

    return "\n".join(result)


def close_bot(args):
    if args:
        return False, "Invalid command."

    return True, "Good bye!"


def main():
    contacts = {}

    print("Welcome to the assistant bot!")

    while True:
        user_input = input("Enter a command: ").strip()

        if not user_input:
            print("Invalid command.")
            continue

        command, args = parse_input(user_input)

        if command in ["close", "exit"]:
            should_exit, response = close_bot(args)
            print(response)

            if should_exit:
                break

        elif command == "hello":
            print(hello(args))

        elif command == "add":
            print(add_contact(args, contacts))

        elif command == "change":
            print(change_contact(args, contacts))

        elif command == "phone":
            print(show_phone(args, contacts))

        elif command == "all":
            print(show_all(args, contacts))

        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()