<h1 align="center">Sprint 3 :rocket:</h1>

<p align="center">
  <img src="https://img.shields.io/badge/Status-CONCLUÍDO-brightgreen?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Conteúdo-DOCKER%20%7C%20AWS%20-blue?style=for-the-badge"/>
</p>

---
## :dart: Desafio

> Aqui detalho, através de um README, a resolução do desafio desenvolvido na sprint.

- [Desafio: Dockerizando uma Aplicação de ETL e Analytics](Desafio/README.md)

## :seedling: Aprendizados

> Aqui compartilho os **principais** conceitos e ferramentas que revisei ou aprendi durante a realização dos cursos listados na plataforma AI/R Learning.

<details>
<summary><strong>:whale: Docker para Desenvolvedores (com Docker Swarm e Kubernetes)</strong> :white_check_mark:</summary>

Este é um curso bem completo, e ao mesmo tempo "direto ao ponto", sobre Docker. Já havia mexido com Docker e Docker Compose, mas nunca tinha mexido com Docker Swarm e Kubernetes.

O curso aborda muito bem os conceitos básicos de docker (Imagens, Containers, Dockerfile, Redes, Volumes, etc), rodando alguns exemplos. Durante todo o curso, fiz diversas anotações no meu Obsidian, para ter um guia de consulta rápida para os principais comandos e conceitos do Docker. Abaixo eu compartilho um pouco deste resumo (não contém as anotações de Swarm e Kubernetes, que estão separadas). Minha única questão é que o curso foi dividido de tal forma que praticamente todo comando é um vídeo, o que torna o curso um pouco cansativo, mas nada que comprometa o aprendizado (por exemplo: um simples vídeo de autenticação poderia cubrir mais de um comando, mas há um vídeo só para o comando de login, outro para logout...).

# 🐳 Docker

## 📦 Containers
- Pacotes de código que **executam uma ação**.
- Baseiam-se em **imagens** para serem criados.
- É possível executar **múltiplos containers** em paralelo.
- O container é **executado** (*runtime*).
- Execução ocorre em **camadas** (*layers*).

---
## 🖼 Imagens
- São o **"projeto"** que o container irá executar.
- Contêm:
  - 📌 **Imagem base**
  - 📂 **Diretório base**
  - ⚙ **Comandos** a serem executados
  - 🌐 **Porta** da aplicação
- A imagem é **programada** (*build time*).

🔍 **Onde encontrar?** → [Docker Hub](https://hub.docker.com)

---
## 🌐 Expondo portas
```bash
docker run -p 8080:80 nginx
```
- **8080** → Porta do **host** (computador)  
- **80** → Porta do **container**  

---
## 🏗 Criando Imagens
1. Criar arquivo **Dockerfile**.
2. Instruções principais:
   - **FROM** → imagem base
   - **WORKDIR** → diretório de trabalho
   - **EXPOSE** → porta da aplicação
   - **COPY** → arquivos a serem copiados

---
## 📋 Exemplo de Dockerfile (Node.js)
```dockerfile
FROM node

WORKDIR /app

COPY package*.json ./

RUN npm install

COPY . .

EXPOSE 3000

CMD ["node", "app.js"]
```

---
## ▶ Rodando imagens
Fluxo: **Imagem → Build → Execução**
```bash
docker build <diretório_da_imagem>
docker run <imagem>
```

---
## 🔄 Alterando imagens
- Requer um novo **build**.
- Utiliza a **cache de layers** para refazer somente as etapas alteradas.

### 🗂 Cache de camadas
- As imagens são divididas em **layers**.
- Cada instrução do Dockerfile representa uma layer.
- Apenas as layers após a alteração são reconstruídas.

---
## 💾 Volumes
> Volumes permitem persistir dados de containers, mesmo após a exclusão deles.
> Todo dado criado por um container é salvo nele, quando o container é removido perdemos os dados.
> Para evitar isso, utilizam-se os volumes.
## Tipos de Volumes
- **Anônimos**: diretórios criados pela flag `-v`, porém com um nome aleatório.
- **Nomeados**: volumes com nomes, podem ser facilmente referenciados.
- **Bind mounts**: uma forma de salvar dados na nossa máquina (**host**), sem o gerenciamento do Docker. Informa-se um diretório para este fim.
## Persistência de Dados
- Ao criar um container com uma imagem, ==todos os arquivos que gerarmos dentro dele serão do container==.
- Quando o container for removido, perderemos estes arquivos.
- Para persistir esses dados, usam-se os volumes.
## Volumes Anônimos
```bash
docker run -v /data
```
## Volumes Nomeados
```bash
docker run -v nome_do_volume:/data
```
ou
```bash
docker run -v nome_do_volume:<diretorio_container>
```
## Bind mount
É um tipo de volume que fica em um diretório especificado na máquina host
Exemplo:
```bash
docker run -v /dir/data:/data`
```
- `/dir/data` é o diretório na nossa máquina (host)
- Desta maneira, o diretório `/dir/data` da nossa máquina será o volume deste container.
## Extras do Bind mount - Atualização em tempo real do projeto
- Ao dar um Bind Mount no diretório do projeto mapeado para o diretório do projeto no container, as atualizações do projeto irão ser refletidas em tempo real.
- Elimina a necessidade de novos builds.
## Criar Volumes
```bash
docker volume create <nome>
```
_Cria um volume nomeado_
## Listar Volumes
```bash
docker volume ls
```
## Inspecionar Volumes
```bash
docker volume inspect <nome>
```
## Remover Volumes
```bash
docker volume rm <nome>
```
_IMPORTANTE: remove os dados_
## Remover Volumes Não-Utilizados
```bash
docker volume prune
```
## Volume Read-Only
```bash
docker run -v volume:/data:ro
```
- `:ro` Read-only


---
## Networks // Redes
- Uma forma de conectar o container a plataformas ou outros containers
- São criadas separadamente dos containers (tal qual os volumes).
- Simplifica a comunicação entre containers.
## Tipos de Comunicação
- **Externa**: conexão com API de um servidor remoto
- **Host**: comunicação com a máquina que está executando o Docker
- **Entre containers**: comunicação que utiliza o driver **bridge** e permite a comunicação entre três ou mais containers.
## Tipos de Redes (drivers)
- **Bridge**: opção padrão do Docker, utilizado quando containers precisam se conectar
- **Host**: permite a conexão entre container e a máquina host
- **macvlan**: conexão a um container via endereço MAC
- **None**: remove todas conexões de redes
- **Plugins**: permite extensões de terceiros para criar redes
## Listando redes
```bash
docker network ls
```
## Criando Redes
```bash
docker network create <name>
```
- `-d <drive_name>`: cria rede com driver especificado.
## Remover Redes
```bash
docker network rm <name>
```
## Conexão Externa
```dockerfile
FROM python:3

RUN apt-get update -y &&\
	apt-get install -y python-pip python-dev

WORKDIR /app

RUN pip install Flask
RUN pip install requests

COPY . .

EXPOSE 5000

CMD ["python", "./app.py"]
```
## Conexão com o Host
```bash
'host.docker.internal'
```
## Conexão com container
```bash
docker run --network <rede> 
```
## Conectar container
```bash
docker network connect <rede> <container>
```
## Desconectar container
```bash
docker network disconnect <rede> <container>
```
## Inspecionar rede
```bash
docker network inspect <nome>
```

---
# 📜 Comandos Essenciais

## 🔖 Alterando nome e tag
```bash
docker tag <nome>:<tag>
```

## 🏷 Nomeando imagem no build
```bash
docker build -t <nome> .
```

## 🔄 Reiniciando container no modo interativo
```bash
docker start -i <container>
```

## 📋 Listando imagens
```bash
docker images
```

## ❌ Removendo imagens
```bash
docker rmi -f <cod-imagem>
```

## 🧹 Limpeza geral (containers, imagens, redes não usadas)
```bash
docker system prune
```

## 🗑 Remover container após utilizar
```bash
docker run --rm <container>
```
*(Remove automaticamente após execução)*

## 📂 Copiando arquivos
- **Container → Host**:
```bash
docker cp <Container>:<path_origem> <path_destino>
```
- **Host → Container**:
```bash
docker cp <path_origem> <Container>:<path_destino>
```

## 🖥 Verificar informações de processamento
```bash
docker top <container>
```

## 🔍 Inspecionar container
```bash
docker inspect <container>
```

## 📊 Verificar uso de recursos
```bash
docker stats
```

## 🔐 Login e Logout
```bash
docker login
docker logout
```

## 🚀 Enviar imagem para o Hub
```bash
docker push <imagem>
```

## 📤 Atualizar imagem no Hub
```bash
docker build -t <imagem>:<nova_tag> <dockerfile_dir>
docker push <imagem>:<nova_tag>
```

## 📥 Baixar imagem
```bash
docker pull <imagem>
```

## Visualizar volumes
```bash
docker volume ls
```


</details>

<br>



## :brain: Exercícios

> Aqui eu discorro acerca dos exercícios que realizei durante os cursos, apresentando as evidências e o link para os códigos desenvolvidos.

<details>
<summary><h3>:open_file_folder: Docker - Carguru e Mascarar Dados</h3></summary>

#### **Resumo**
Neste exercício, que é o único da sprint, foi solicitada a construção de uma imagem que rode o script `carguru.py` dentro de um container, utilizando o Docker.

Na etapa seguinte, deve-se criar um script Python para imprimir hashes (gerados a partir de strings recebidas no input) na tela. Posteriormente, uma imagem Docker é criada (com o nome `mascarar-dados`) para executar o script que foi criado.


#### **Etapas**

##### Etapa 1 - Construa uma imagem a partir de um arquivo de instruções `Dockerfile` que execute o código `carguru.py`. Após a criação, execute um container a partir da imagem criada.

Para isso, foi criado o seguinte `Dockerfile`:

```Dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY . .

CMD ["python3", "scripts/carguru.py"]
```

que roda uma versão leve de Python 3.11, copia o conteúdo do diretório atual para o diretório `/app` dentro do container, e executa o script `carguru.py` que está dentro da pasta `scripts`.

Agora, podemos dar o build na imagem:

<img src="Evidencias/build_carguru.png"/>

E então, rodar o container a partir da imagem criada:

<img src="Evidencias/exec_carguru.png"/>


##### Etapa 2 - Criar um script Python que constantemente espera por uma string do usuário, gera uma hash da string utilizando o SHA-1, imprime a hash na tela (com o `hexdigest`). Após isso, criar uma imagem Docker chamada `mascarar-dados` que execute o script criado.

Para isso, foi criado o script `hashify.py` dentro da pasta `scripts`:

```python
from hashlib import sha1

def hashify(text: str) -> str:
    output = sha1(text.encode('utf-8')).hexdigest()
    return output

if __name__ == "__main__":
    print("Seja bem vindo!")
    print("Digite 'sair' para encerrar o programa.")
    print("Digite o texto que deseja hashear:")
    while True:
        user_input = input(">>> ")
        if user_input.lower() == 'sair':
            print("Programa encerrado.")
            break
        else:
            hashed_output = hashify(user_input)
            print(f"Texto hasheado: {hashed_output}")
```

Este script utiliza a biblioteca `hashlib` para gerar o hash SHA-1 da string fornecida pelo usuário. O programa fica em um loop, esperando por entradas do usuário, e imprime o hash correspondente até que o usuário digite "sair".

Uma vez criado o script, podemos criar o `Dockerfile` para esta etapa:

```Dockerfile
FROM python:3.11-slim

WORKDIR /main

COPY . .

CMD ["python3", "scripts/hashify.py"]
```

Este `Dockerfile` é similar ao anterior, mas agora o diretório de trabalho é `/main`, e o script que será executado é o `hashify.py`.

Agora, podemos dar o build na imagem, com o nome `mascarar-dados`:

<img src="Evidencias/build_mascarar-dados.png"/>

Agora podemos rodar o container a partir da imagem criada. Adicionalmente, utilizei o `sha1sum` do Linux para verificar se o hash gerado pelo script está correto:

<img src="Evidencias/exec_mascarar-dados.png"/>


</details>


## :mortar_board: Certificados

<img src="Certificados/certificado_docker.jpg" width="500"/>
<br>
<br>
<img src="Certificados/badge_aws_accreditation.png" width="300"/>

[Link para verificar o badge](https://www.credly.com/badges/9dfdcc47-a287-460d-b343-3c272ad98d71/public_url)


<p align="center"> <sub>Feito por Rafael Ferrão</sub> </p>