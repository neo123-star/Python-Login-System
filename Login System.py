import hashlib
import secrets
import time
import json

users = {}
with open("Login System/data/users.json", "r") as file:
    users = json.load(file)

def register(users):
    while True:
        username = input("Choose your username: ")
        if username in users:
            print("Your username is already taken")
        elif len(username)<3:
            print("Your username is too short")
        else:
            break
    while True:    
        password = input("Choose your password: ")
        if len(password)<8:
            print("Your password must contain at least 8 characters")
        else:
            break
    salt = secrets.token_bytes(16)
    users[username] = {"salt": salt.hex(), 
                       "hash": hashlib.scrypt(password.encode(),
                                salt=salt,
                                n=2**14,
                                r=8,
                                p=1).hex(),
                        "attempts": 0,
                        "status": None}
    with open("Login System/data/users.json", "w") as file:
        json.dump(users, file)
    
    return "Registration successfull!"


def login(users):
    while True:
        username = input("Introduce your username: ")
        if username in users:
            break
        else:
            print("Your username does not exist, try again")
    while True:
        if users[username]["status"] is not None:
            if time.time()<users[username]["status"]:
                return "Too many attpempts try again later"
            if time.time()>users[username]["status"]:
                users[username]["status"] = None
                users[username]["attempts"] = 0
        else:
            while True:
                password = input("Introduce your password: ")
                if secrets.compare_digest(users[username]["hash"],hashlib.scrypt(password.encode(),
                                        salt=bytes.fromhex(users[username]["salt"]),
                                        n=2**14,
                                        r=8,
                                        p=1).hex()):
                    return "You have been logined!"
                else:
                    print("Your password is not valid, try again")
                    if users[username]["attempts"] < 4:
                        users[username]["attempts"] += 1


                        break
                    else:
                        users[username]["status"] = time.time()+60
                        break
            


def change_password(users):
    while True:
        username = input("Introduce your login: ")
        if username in users:
            while True:
                if users[username]["status"] is not None:
                    if time.time()<users[username]["status"]:
                        return "Too many attpempts try again later"
                    if time.time()>users[username]["status"]:
                        users[username]["status"] = None
                        users[username]["attempts"] = 0
                else:
                    while True:
                        password = input("Introduce your password: ")
                        if secrets.compare_digest(users[username]["hash"],hashlib.scrypt(password.encode(),
                                                salt=bytes.fromhex(users[username]["salt"]),
                                                n=2**14,
                                                r=8,
                                                p=1).hex()):
                            while True:
                                new_password = input("Introduce your new password: ")
                                if len(new_password)>=8:
                                    if new_password!=password:
                                        confirm = input("Introduce it one more time: ")
                                        if new_password == confirm:
                                            new_salt = secrets.token_bytes(16)
                                            users[username] = {"salt": new_salt.hex(),
                                                        "hash": hashlib.scrypt(new_password.encode(),
                                                        salt=new_salt,
                                                        n=2**14,
                                                        r=8,
                                                        p=1).hex(),
                                                        "attempts": 0,
                                                        "status": None}
                                            with open("Login System/data/users.json", "w") as file:
                                                json.dump(users, file)
                                            break
                                        else:
                                            print("Try again")
                                    else:
                                        print("Your password must be different")
                                else:
                                    print("Your password must be at least 8 characters long")
                            return "You changed your password"
                        else:
                            print("Your password is not valid, try again")
                            if users[username]["attempts"] < 4:
                                users[username]["attempts"] += 1
                                break
                            else:
                                users[username]["status"] = time.time()+60
                                break
        else:
            print("Your login does not exist, try again")
            

def delete_user(users):
    while True:
        username = input("Introduce your login: ")
        if username in users:
            while True:
                if users[username]["status"] is not None:
                    if time.time()<users[username]["status"]:
                        return "Too many attpempts try again later"
                    if time.time()>users[username]["status"]:
                        users[username]["status"] = None
                        users[username]["attempts"] = 0
                else:
                    while True:
                        password = input("Introduce your password: ")
                        if secrets.compare_digest(users[username]["hash"],hashlib.scrypt(password.encode(),
                                                salt=bytes.fromhex(users[username]["salt"]),
                                                n=2**14,
                                                r=8,
                                                p=1).hex()):
                            while True:
                                question = input("Do you want to delete your account? yes/no: ")
                                if question == "no":
                                    return "You did not deleted your account"
                                elif question == "yes":
                                    del users[username]
                                    with open("Login System/data/users.json", "w") as file:
                                        json.dump(users, file)
                                    return "Your account has been deleted"
                                else:
                                    print("Please say yes or no")
                        else:
                            print("Your password is not valid, try again")
                            if users[username]["attempts"] < 4:
                                users[username]["attempts"] += 1
                                break
                            else:
                                users[username]["status"] = time.time()+60
                            break
        else:
            print("Your login does not exist, try again")


while True:
    print("1.Register", "2.Login", "3.Exit", sep="\n")
    accion = input("Choose number: ")
    if accion == "1":
        print(register(users))
    elif accion == "2":
        is_loggined = login(users)
        if is_loggined == "You have been logined!":
            print(is_loggined)
            while True:
                print("1.Change password", "2.Delete account", "3.Log out", sep="\n")
                num = input("Choose number: ")
                if num == "1":
                    print(change_password(users))
                elif num == "2":
                    accept = delete_user(users)
                    if accept == "You did not deleted your account" or accept == "Too many attpempts try again later":
                        print(accept)
                    else:
                        print(accept)
                        break
                elif num == "3":
                    break
                else:
                    print("Invalid choise")
        else:
            print(is_loggined)
    elif accion == "3":
        break
    else:
        print("Invalid choise")