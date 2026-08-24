import os
import time


def create_file(file_path):
    if os.path.exists(file_path):
        print(file_path, "is ok")
    else:
        try:
            with open(file_path, "w", encoding="utf-8"):
                pass
        except Exception as exc:
            print(exc)


def registration(users_path):
    clear()
    user_name = input("Enter your nickname: ")

    with open(users_path, "r", encoding="utf-8") as file:
        for line in file:
            clean_line = line.strip().split()
            nickname = clean_line[0]
            password = clean_line[1]

            if nickname == user_name:
                print(f"Hi {user_name}! Welcome back.")
                user_password = input("Enter your password: ")
                if user_password == password:
                    print("Successful login!")
                else:
                    print("Incorrect password")
                break
        else:
            with open(users_path, "a", encoding="utf-8") as file:
                print("New user")
                user_password = input("Create password: ")
                file.write(f"{user_name} {user_password}\n")
                return user_name

        return user_name


def send_message(message, chat):
    with open(chat, "a") as file:
        file.write(f"{user_name} -------- {time.asctime()}\n{message}\n\n")
    clear()
    with open(chat, "r") as file:
        clear()
        print(file.read())


def clear():
    os.system('cls' if os.name == 'nt' else 'clear')


def create_chat():
    pass


def open_chat():
    pass


def remove_chat():
    pass


def leave_chat():
    pass


def show_chats():
    pass


version_name = "maxV2"
commands = """
            ---COMMANDS---

/help                   output all commands with description
/chat -o <chat_name>    open the chat
/chat -c <chat_name>    create new chat
/chat -r <chat_name>    remove the chat
/chat -l                list of chats
/exit                   leave the chat
/clear                  clear the console
/so                     sign out of profile
/quit                   close the app

любой ввод без слэша является текстом сообщения и отправляетя в текущий чат
"""


default_directory_path = os.getcwd()
default_users_path = os.path.join(default_directory_path, "users.txt")
default_chat_path = os.path.join(default_directory_path, "chat_general.txt")

create_file(default_users_path)
create_file(default_chat_path)


user_name = registration(default_users_path)
current_chat_path = default_chat_path
print(commands)
input("Press any key for continue . . .")


while True:
    name_chat = os.path.splitext(current_chat_path)[0]
    user = input(f"{version_name}@{user_name}~{name_chat}: ")

    if user and user[0] == '/':
        user_command = user[1::]

        # match mb
        if user_command == "clear":
            clear()
        elif user_command == "quit":
            break
        elif user_command == "so":
            registration(default_users_path)
        elif user_command == "exit":
            leave_chat()
        elif user_command == "chat -o":
            open_chat()
        elif user_command == "chat -r":
            remove_chat()
        elif user_command == "chat -c":
            create_chat()
        else:
            print("Command didn't found. Use /help for more information")

    elif current_chat_path and user:
        send_message(user, current_chat_path)

    if not current_chat_path and user:
        print(
            "No chat selected. To select a chat, enter: /chat -o <chat_name>\n"
            "View the list of chats: /chat -l"
        )

input("Press any key for exit . . .")


# ввод неправильного пароля
# выбор чата; выход из чата; создание чата; удаление чата
# по умолчанию пользователь нахдится не в чате и не может отправлять сообщение
