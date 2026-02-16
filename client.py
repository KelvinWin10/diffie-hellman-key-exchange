import socket
import random
# BOB
HOST = '127.0.0.1'
PORT = 8888

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

data = client.recv(1024).decode()
p, g, alicesA = map(int, data.split(","))


B  = random.randint(0, 10000)

def get(p,g):
    yes = g**B%p
    return str(yes)

tosend = get(p,g).encode()
print(f"our b is: {tosend.decode()}")
client.sendall(tosend)


print(f"p = {p}, g = {g}, AlicesA = {alicesA}")
K = int(alicesA) **B%p

print(f"the real secret is: {K}")
