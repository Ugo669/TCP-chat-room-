import threading
import socket

host = "127.0.0.1"
port = 51000


server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.listen
users = []
user_names = [] 

def broadcast(message):

    for user in users:
        user.send(message)

def handler(user):
    while True:
        try:
            message = user.revc(1024)
            broadcast(message)
        except:
            index = users.index(user)
            user.remove(user)
            user.close
            user_name = user_names[index]
            broadcast(f'{user_name}has left the room' .endcode("utf-8"))
            user_names.remove(user_name)

            break

def recieve():
    while True:
        print("chart server up and runninng..........")
        user, address = server.accept()
        print(f'connection establishe with{str(address)}')
        user.send('user_name'.encode("utf-8"))
        user_name= user.recv(1024)
        user_names.append(user_name)
        user.append(user)
        print(f'the username of of this user is{user_name}.'.encode("utf-8"))
        broadcast(f'{user_name}has joined the room ')
        user.send("you are now connnected".encode("utf-8"))
        thread = threading.Thread(target=handler)
        thread.start()
        
if __name__ == "__main__":
    recieve()
