import socket
s=socket.socket()
host=socket.gethostname()
port=1234
s.bind((host,port))
#s.bind(('',port))
s.listen(1)
c,addr=s.accept()
print("Got connection from",addr)
while True:
    
    messg="server=>"+input()
    c.send(messg.encode())
    print ((c.recv(1234)).decode())
