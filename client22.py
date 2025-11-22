import socket
#create a socket object
s=socket.socket()

#define the port on which you want to connect
port=1234
#connect to the server on local computer
s.connect(('127.0.0.1',port))
#s.connect(('localhost',port))
#receive data from the server
print((s.recv(1234)).decode())

#close the connection
s.close()
