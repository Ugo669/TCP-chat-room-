import threading
import socket
user_name = input("chose a user name")
user = socket.socket(socket.AF_INET, socket.SOCK_STREAM, "utf-8")
user.connect(('127.0.0.1', 51000))

def client_recv():
    while True:
        try:
            message = user.recv(1024).decode("utf-8")
            if message == "username":
                user.send(user_name.encode("utf-8"))
            else:

                print(message)
        except:
            print("message error")

            user.close

def client_send():
    while True:
        message =f"{user_name}, {input("")}"
        user.send(message.encode("utf-8"))
        revc_threading= threading.thread(target= client_recv)
        revc_threading.start()
        send_threading = threading.Thread(target= client_recv)
        send_threading.start()

            
