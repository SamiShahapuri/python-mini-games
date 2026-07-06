from cryptography.fernet import Fernet


master_passwd = input("What is the master password? ")

def view():
    with open("passwords.txt","r") as f:
        for line in f.readlines():
            data = line.rstrip()
            user , passw = data.split("|")
            print(f"USER : {user} | PASSSWORD : {passw}")
            

def add():
    name = input("Account name: ")
    passwd = input("password: ")
    
    with open("passwords.txt","a") as f:
        f.write(name + "|" + passwd + "\n")


while True:
    mode = input("would u like to add a new password or view existing ones (view,add)? (press q to quit) ").lower()
    if mode == 'q':
        break
    
    if mode == "view":
        view()
    elif mode == "add":
        add()
    else:
        print("invalid choice")
        continue # moves to the top of loop again    
