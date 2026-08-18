import socket 
print('simple port scanner ')

target = input("enter the target ip address:")

start_port = 1
end_port = 1000

for port in range(start_port, end_port+1):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    result = s.connect_ex((target,port))

    if result == 0:
        print("port", port," is open")

        s.close()

    