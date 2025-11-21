# Servidor Web simples - Questão 01
# Importa o módulo socket
from socket import *
import sys

# Criar socket TCP
serverSocket = socket(AF_INET, SOCK_STREAM)

# Prepara o socket do servidor
serverPort = 6789                # porta
serverSocket.bind(('', serverPort))
serverSocket.listen(1)           

while True:
    # Estabelece a conexão
    print('Ready to serve on port', serverPort, '...')
    connectionSocket, addr = serverSocket.accept()
    
    try:
        # Recebe a mensagem do cliente
        message = connectionSocket.recv(1024).decode()

        # Se a mensagem estiver vazia
        if not message:
            connectionSocket.close()
            continue

        filename = message.split()[1]
        f = open(filename[1:]) 
        outputdata = f.read() 

        # Envia a linha de status do cabeçalho HTTP
        # Monta cabeçalhos simples 
        response_headers = "HTTP/1.1 200 OK\r\n"
        response_headers += "Content-Length: {}\r\n".format(len(outputdata.encode()))
        response_headers += "Content-Type: text/html; charset=utf-8\r\n"
        response_headers += "\r\n"
        connectionSocket.send(response_headers.encode())
        

        # Envia o conteúdo do arquivo ao cliente
        # Enviamos todo o conteúdo de uma vez
        connectionSocket.send(outputdata.encode())

        # Fecha a conexão com o cliente
        connectionSocket.close()
        
    except IOError:
        #Mensagem de erro 404 se o arquivo não for encontrado
        error_body = "<html><body><h1>404 Not Found</h1></body></html>"
        error_headers = "HTTP/1.1 404 Not Found\r\n"
        error_headers += "Content-Length: {}\r\n".format(len(error_body.encode()))
        error_headers += "Content-Type: text/html; charset=utf-8\r\n"
        error_headers += "\r\n"
        connectionSocket.send(error_headers.encode())
        connectionSocket.send(error_body.encode())
        # Fecha o socket do cliente
      
        connectionSocket.close()
        
serverSocket.close()
sys.exit() # Encerra o programa
