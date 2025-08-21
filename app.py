'''
A função escrever_arquivo_binario recebe um número inteiro e uma string, converte-os para formato binário e os grava em um arquivo:
- O número é transformado em 4 bytes (struct.pack("i", numero)).
- O texto é convertido em bytes (.encode("utf-8")).

A função ler_arquivo_binario faz o processo inverso:
- Lê os primeiros 4 bytes do arquivo e converte de volta para inteiro (struct.unpack).
- Lê o restante e converte de bytes para string (.decode("utf-8")).
'''

import struct

# Função para escrever dados em um arquivo binário
def escrever_arquivo_binario(nome_arquivo, numero, texto):
    with open(nome_arquivo, "wb") as arquivo: #wb = write binary
       
        arquivo.write(struct.pack("i", numero)) #converte para forma binária
        
        # Guardamos a string convertida para bytes
        arquivo.write(texto.encode("utf-8"))

# Função para ler dados de um arquivo binário
def ler_arquivo_binario(nome_arquivo):
    with open(nome_arquivo, "rb") as arquivo: #rb = read binary
        # Lemos os primeiros 4 bytes (inteiro de 32 bits)
        numero_bytes = arquivo.read(4)
        numero = struct.unpack("i", numero_bytes)[0] # converte para número inteiro

        # Lemos o restante do arquivo como string
        texto_bytes = arquivo.read()
        texto = texto_bytes.decode("utf-8")

    return numero, texto

# Exemplo de uso
escrever_arquivo_binario("dados.bin", 123, "Olá, mundo!")
numero, texto = ler_arquivo_binario("dados.bin")

print(f"Número lido: {numero}")
print(f"Texto lido: {texto}")
