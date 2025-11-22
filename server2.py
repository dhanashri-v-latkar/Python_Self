import socket
#next create a socket object
s=socket.socket()
print("Socket successfully created")

#reserve a port on your computer in our case it is 12345 but it can be anything
port=1234

#Next bind to the port,we have not types any ip in the ip field
#instead we have inputted an empty string,this makes the server listen
#to requests coming from other computers on the N/W
s.bind(('',port))
print("socket binded to %s" %(port))

#put the socket inot listening mode
s.listen(1)
print("socket is listening")

#a forever loop until we interrupt it or an error occurs

while True:

    #establish connection with client
    c, addr = s.accept()
    #print("got connection from ",addr)
    #send a thank you msg to client
    c.send(('Thankyou for connecting').encode())

    #close the connection with the client
    c.close()











    
