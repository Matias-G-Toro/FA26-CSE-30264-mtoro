import socket
message = "HELLO2 RandomID SIMPLE AuthTestOnly39#"
server_address_port = ("129.74.152.140", 54000)

client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
client_socket.sendto(message.encode("utf-8"), server_address_port)
print(server_address_port, message)
response = client_socket.recvfrom(1024)
print(response.decode("utf-8"))
