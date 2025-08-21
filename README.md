#  Leitura e escrita em arquivos binários Uso de open(“rb”/”wb”), manipulação de bytes, exemplos práticos usando Python


Na programação, os **arquivos** são usados para armazenar dados de forma persistente.  

Existem dois tipos principais de arquivos:

- **Arquivos de texto**: guardam caracteres legíveis (ex.: `.txt`, `.csv`).
- **Arquivos binários**: guardam os dados em sua forma bruta, diretamente em bytes (ex.: `.bin`, imagens, áudios, executáveis).

---

## Vantagens dos Arquivos Binários
A principal vantagem dos arquivos binários é a **eficiência** no armazenamento e na leitura, já que não precisam de conversões para texto.  

🔹 **Exemplo**:  
- O número inteiro `1000` em um arquivo de texto ocupa **4 caracteres** (`'1000'`).  
- Em um arquivo binário, pode ocupar apenas **4 bytes fixos**.  

---

## Modos de Abertura de Arquivos Binários em Python

Ao abrir arquivos binários em Python, usamos a função `open()` com os seguintes modos:

- `"rb"` → leitura em modo binário.  
- `"wb"` → escrita em modo binário (cria/substitui o arquivo).  
- `"r+b"` → leitura e escrita em modo binário.  

---

## Conversão para Bytes

Para gravar dados binários corretamente, é preciso converter os valores em bytes.  

- `"String"` → método .encode('utf-8').

- `"Inteiros"` → método .to_bytes(tamanho, byteorder).

Ou, de forma mais robusta, a biblioteca `"struct"`, que converte diferentes tipos de dados em representações binárias padronizadas.

