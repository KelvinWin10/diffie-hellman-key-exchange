import socket
import random
# ALICE
def getp():
    while True:
        num = random.randint(1000, 5000)
        for i in range(2, int(num**0.5) + 1):
            if num % i == 0:
                break
        else:
            return num

HOST = '127.0.0.1'
PORT = 8888


A =  random.randint(0, 10000)
def alicepublic(p,g):
    yes = g**A%p
    return yes


server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

print("Listening")
client, ip = server.accept()
print("Connected:", ip)


p = getp()
g = random.randint(2, p-1)


print(f"generated p = {p}, g = {g}, A = {A}, our calculatedA = {alicepublic(p,g)}")
client.sendall(f"{p},{g},{alicepublic(p,g)}".encode())

bobsB = client.recv(1024).decode()
print(f"bob's B- {bobsB}")

K = int(bobsB) **  A %p

print(f"the real secret is: {K}")