<h1 align="center">Sprint 2 :rocket:</h1>

<p align="center">
  <img src="https://img.shields.io/badge/Status-EM%20ANDAMENTO-brightgreen?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Conteúdo-SQL%20%7C%20Git%20%7C%20Markdown-blue?style=for-the-badge"/>
</p>

---

## :dart: Desafio

> Aqui detalho, através de um README, a resolução do desafio desenvolvido na sprint.

- [Desafio: Modelagem de Dados Relacional e Dimensional com Linguagem SQL](Desafio/README.md)

## :seedling: Aprendizados

> Aqui compartilho os **principais** conceitos e ferramentas que revisei ou aprendi durante a realização dos cursos listados na plataforma AI/R Learning.

<details>
<summary><strong>:snake: Python 3 - Curso Completo do Básico ao Avançado</strong> :white_check_mark:</summary>

Já conhecia Python anteriormente, mas, assim como todos os cursos ministrados pelo Leonardo Leitão, este curso é excelente para mergulhar nos conceitos fundamentais e em alguns "extras" da linguagem, até mesmo para quem já tem alguma experiência. Sempre acabo aprendendo algo novo e revisando conceitos importantes. 

Já conhecia este instrutor por ter feito alguns cursos dele anteriormente (na época, se chamava javascript webmoderno).

Aqui cito alguns dos principais conceitos que me chamaram atenção neste curso:

- **Seção 9 - Leitura Básica vs Stream**: A diferença entre ler um arquivo inteiro de uma vez e ler linha por linha, o que é útil para arquivos grandes. Se formos pensar em um contexto de Big Data, essa diferença é essencial para evitar os problemas de memória ao carregar um arquivo muito grande de uma só vez para a memória principal.

- **Seção 10 - Generators**: Já estava familiarizado com list comprehensions, e também utilizava o `range` para gerar listas de números. No entanto, não era familiarizado com o conceito de generators, e achei interessante criar um iterador que gera números de uma sequência sob demanda.

- **Seção 11 - Funções**: Como de costume, o Leonardo Leitão sempre se aprofunda nos conceitos avançados de funções, até mesmo aqueles que estão muito mais presentes em linguagens de paradigma puramente funcional, como Haskell, Elixir, etc (embora estes sejam abordados em uma seção posterior). Não havia me aprofundado no conceito de **Decorators**, e achei interessante como ele pode ser utilizado no python. Me lembrou um pouco de alguns recursos do Spring Boot no Java. Acabei empregando os decorators no meu último exercício desta sprint, para fazer uma geração de logs do meu script de ETL. (Agora enquanto escrevo isso, não fiz o desafio ainda, mas talvez eu utilize os decorator para gerar logs de execução).

- **Seção 13 - Orientação a Objetos**: Já estou bem familiarizado com os conceitos de OO, embora não tenha utilizado muito em Python, portanto acho que é bom ver como o Python implementa esses conceitos. A utilização de properties para encapsular atributos e métodos é algo que até então eu não tinha visto em Python.

- **Seção 15 - Programação Funcional**: Já conhecia alguns conceitos de programação funcional por já ter estudado linguagens funcionais "puras". Mas é sempre interessante estar ciente destes conceitos em Python, visto que muito do que é feito em Python segue os paradigmas funcionais e creio que este paradigma, em algumas situações, ajuda a manter o código mais limpo e legível.

Por fim, é sempre muito bom fazer qualquer curso do Leonardo Leitão, pois ele sempre traz uma didática excelente e uma abordagem prática dos conceitos. Sempre há um *deep dive* em conceitos que muitas vezes não estamos tão familiarizados.

</details>

<br>



## :brain: Exercícios

> Aqui eu discorro acerca dos exercícios que realizei durante os cursos, apresentando as evidências e o link para os códigos desenvolvidos. A depender do exercício, haverá uma explicação mais detalhada do que foi feito.

<details>
<summary><h3>:open_file_folder: Python - Básico</h3></summary>

#### **Resumo**
Os exercícios desta seção são voltados para a prática de conceitos básicos de Python, incluindo também manipulação de arquivos e orientação a objetos. 

Nos exercícios que forem mais simples, serei breve nas explicações.


#### **Exercícios**

1. [ex1.py](Exercicios/basico/ex01.py)

    **Dada a seguinte lista:**
    **`a = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]`.**
    **Faça um programa que gere uma nova lista contendo apenas números ímpares.**

   ```python
    a = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

    a = [num for num in a if num % 2 != 0]

    print(a)

   ```

   Havia outra forma de fazer isso utilizando um loop `for`, mas achei mais interessante utilizar uma list comprehension para deixar mais conciso e "pythônico".

2. [ex2.py](Exercicios/basico/ex02.py)

    **Verifique se cada uma das palavras da lista `['maça', 'arara', 'audio', 'radio', 'radar', 'moto']` é ou não um palíndromo.**

   ```python
    palavras = ["maça", "arara", "audio", "radio", "radar", "moto"]

    def verifica_palindromo(palavra):
        left_p = 0
        right_p = len(palavra) - 1

        while left_p < right_p:
            if palavra[left_p] != palavra[right_p]:
                return False
            left_p += 1
            right_p -= 1
        return True


    for palavra in palavras:
        if verifica_palindromo(palavra):
            print(f"A palavra: {palavra} é um palíndromo")
        else:
            print(f"A palavra: {palavra} não é um palíndromo")

   ```

    Bem simples também, aqui eu vejo diferentes formas de resolver o exercício:
    - Utilizando o método `reversed`, para inverter a palavra e comparar com a original. Assim, com certeza é a forma mais sucinta e rápida de fazer. Porém há o "processamento" de inverter e a memória para armazenar a palavra invertida.
    - Utilizando duas pilhas, uma com cada metade da palavra (ovo: ra-d-ar), dar um `pop` no elemento extra (caso seja palavra de tamanho ímpar), e ir comparando os topos das pilhas.
    - E por fim, a solução que escolhi (uma abordagem mais de leetcoode), que é utilizar dois ponteiros que "deslizam", um no início (left) e outro no final (right) da palavra, e ir comparando os caracteres até que os ponteiros se encontrem no meio da palavra. A vantagem é que esta é uma solução *in-place*, ou seja, não utiliza memória extra.

3. [ex3.py](Exercicios/basico/ex03.py)

    **Dada as listas a seguir:**

    `primeirosNomes = ['Joao', 'Douglas', 'Lucas', 'José']`
    `sobreNomes = ['Soares', 'Souza', 'Silveira', 'Pedreira']`
    `idades = [19, 28, 25, 31]`
    
    **Faça um programa que imprima o dados na seguinte estrutura: "índice - primeiroNome sobreNome está com idade anos".**

    **Exemplo: 0 - João Soares está com 19 anos**


    ```python
    primeirosNomes = ["Joao", "Douglas", "Lucas", "José"]
    sobreNomes = ["Soares", "Souza", "Silveira", "Pedreira"]
    idades = [19, 28, 25, 31]

    info_pessoas = zip(primeirosNomes, sobreNomes, idades)

    for i, (nome, sobrenome, idade) in enumerate(info_pessoas):
        print(f"{i} - {nome} {sobrenome} está com {idade} anos")
    ```

    Utilizo um `zip` para agrupar as listas, e depois um `enumerate` para obter o índice de cada elemento. Assim, consigo percorrer uma lista 
    
    `[(0, (nome_0, sobrenome_0, idade_0)), ..., (n, (nome_n, sobrenome_n, idade_n))]` 
    
    e imprimir a informação formatada.

4. [ex4.py](Exercicios/basico/ex04.py)

    **Escreva uma função que recebe uma lista e retorna uma nova lista sem elementos duplicados. Utilize a lista a seguir para testar sua função.**

    **`['abc', 'abc', 'abc', '123', 'abc', '123', '123']`**


    ```python
    lista = ["abc", "abc", "abc", "123", "abc", "123", "123"]

    nova_lista = list(set(lista))

    print(nova_lista)
    ```

    Provavelmente uma das formas mais simples e concisas de fazer isso. Simplesmente converto a lista em um `set`, eliminando as duplicatas, e depois converto de volta para uma lista.

5. [ex5.py](Exercicios/basico/ex05.py)

    **Leia o arquivo person.json, faça o parsing e imprima seu conteúdo.**

    ***Dica: leia a documentação do pacote json***

    ```python
    import json

    json_data = open("person.json", "r")
    data = json.load(json_data)
    json_data.close()

    print(data)

    ```

    Neste exercício, basta realiza a leitura do arquivo JSON e fazer o parsing utilizando a biblioteca `json` do Python. Para isso, utilizei o método `load` para carregar o conteúdo do arquivo para a variável data.

6. [ex6.py](Exercicios/basico/ex06.py)

    **Implemente a função my_map(list, f) que recebe uma lista como primeiro argumento e uma função como segundo argumento. Esta função aplica a função recebida para cada elemento da lista recebida e retorna o resultado em uma nova lista.**

    **Teste sua função com a lista de entrada `[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]` e com uma função que potência de 2 para cada elemento.**

    ```python
    def my_map(list, f):
        return [f(x) for x in list]


    lista = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]


    print(my_map(lista, lambda x: x**2))
    ```

    Neste exercício, criei a função `my_map` conforme solicitado. Recebe uma lista e uma função como parâmetro. A função é aplicada a cada elemento da lista, e o resultado é retornado em uma nova lista.

    Para deixar mais conciso, utilizei uma função lambda para fazer a função de potência de 2.

7. [ex7.py](Exercicios/basico/ex07.py)


    **Escreva um programa que lê o conteúdo do arquivo texto arquivo_texto.txt e imprime o seu conteúdo.**

    ***Dica: leia a documentação da função open(...)***


    ```python
    with open("arquivo_texto.txt", "r") as file:
        content = file.read()

    print(content, end="")

    ```

    Bem simples também, apenas realizei a leitura do arquivo texto utilizando a função `open` e o método `read` para ler todo o conteúdo do arquivo. Utilizei o `with` para garantir que o arquivo seja fechado corretamente após a leitura.

    Por fim, só imprimi o conteúdo do arquivo (usando o `end=""` para evitar a quebra de linha extra no final para a Udemy aceitar o resultado).


8. [ex8.py](Exercicios/basico/ex08.py)

    **Escreva uma função que recebe um número variável de parâmetros não nomeados e um número variado de parâmetros nomeados e imprime o valor de cada parâmetro recebido.**

    **Teste sua função com os seguintes parâmetros:**

    **`(1, 3, 4, 'hello', parametro_nomeado='alguma coisa', x=20)`**

    ```python
    def print_params(*args, **kwargs):
        for arg in args:
            print(arg)
        for arg in kwargs.values():
            print(arg)

    print_params(1, 3, 4, "hello", parametro_nomeado="alguma coisa", x=20)
    ```

    Apenas criei uma função que recebe X parâmetros não nomeados e Y paranamed, e imprimi cada um deles. Utilizei o `*args` para os parâmetros não nomeados e `**kwargs` para os nomeados (que são passados como um dicionário).


9. [ex9.py](Exercicios/basico/ex09.py)

    **Implemente a classe Lampada. A classe Lâmpada recebe um booleano no seu construtor, Truese a lâmpada estiver ligada, False caso esteja desligada. A classe Lampada possuí os seguintes métodos:**

    **`liga()`: muda o estado da lâmpada para ligada**

    **`desliga()`: muda o estado da lâmpada para desligada**

    **`esta_ligada()`: retorna verdadeiro se a lâmpada estiver ligada, falso caso contrário**

    **Para testar sua classe:**

    **Ligue a Lampada**

    **Imprima: A lâmpada está ligada? True**

    **Desligue a Lampada**

    **Imprima: A lâmpada ainda está ligada? False**

    ```python
    class Lampada:
        def __init__(self, ligada=False):
            self.ligada = ligada

        def liga(self):
            self.ligada = True

        def desliga(self):
            self.ligada = False

        def esta_ligada(self):
            return self.ligada


    lamp = Lampada()

    lamp.liga()
    print("A lâmpada está ligada?", lamp.esta_ligada())

    lamp.desliga()
    print("A lâmpada está ligada?", lamp.esta_ligada())
    ```

    Exercício bem simples de POO. Apenas criei a classe `Lampada` com os métodos solicitados, onde o atributo `ligada` é um booleano que indica se a lâmpada está ligada ou não. 

10. [ex10.py](Exercicios/basico/ex10.py)

    **Escreva uma função que recebe uma string de números separados por vírgula e retorne a soma de todos eles. Depois imprima a soma dos valores.**

    **A string deve ter valor `"1,3,4,6,10,76"`**

    ***Importante: Esperamos que você utilize `split()` em seu código.***


    ```python
    def sum(str_nums):
        sum = 0
        for num in str_nums.split(","):
            sum += int(num)
        return sum

    str = "1,3,4,6,10,76"
    print(sum(str))
    ```

    Neste exercício, é como se a lista de valores que queremos somar estivesse codificada em uma string, com separação por vírgulas. Utilizando o método `split(",")`, praticamente todo o serviço é feito, com esta string sendo dividida em uma lista de strings. Posteriormente, percorro a lista e converto cada string em um inteiro, somando-os para obter o resultado final. Como todas as strings são números, não há contratempos.

11. [ex11.py](Exercicios/basico/ex11.py)

    **Escreva uma função que recebe como parâmetro uma lista e retorna 3 listas: a lista recebida dividida em 3 partes iguais. Teste sua implementação com a lista abaixo**

    **`lista = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]`**

    ```python
    def divide_lista(list, divs):
        result = []
        if len(list) % divs == 0:
            n = len(list) // divs

        for i in range(divs):
            new_list = list[i * n : i * n + n]
            result.append(new_list)
        return result


    result = divide_lista([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12], 3)
    print(" ".join(str(lst) for lst in result))
    ```

    Para deixar a solução deste exercícios mais interessante, tentei torná-la uma solução generalizada, onde o usuário pode informar quantas partes deseja dividir a lista. Para isso, criei a função `divide_lista(list, divs)`, que recebe a lista e o número de divisões como parâmetros. A função calcula o tamanho de cada parte e, em seguida, percorre a lista, criando sublistas e adicionando-as a uma lista de resultados. Tudo isto levando em consideração se a lista pode ser dividida igualmente ou não.

    A função retorna uma lista contendo as sublistas divididas. No final, imprimo o resultado formatado. Acho que essa solução ficou bem mais interessante.

12. [ex12.py](Exercicios/basico/ex12.py)

    **Dado o dicionário a seguir:**

    **`speed = {'jan':47, 'feb':52, 'march':47, 'April':44, 'May':52, 'June':53, 'july':54, 'Aug':44, 'Sept':54}`**

    **Crie uma lista com todos os valores (não as chaves!) e coloque numa lista de forma que não haja valores duplicados.**

    ```python
    speed = {
        "jan": 47,
        "feb": 52,
        "march": 47,
        "April": 44,
        "May": 52,
        "June": 53,
        "july": 54,
        "Aug": 44,
        "Sept": 54,
    }

    speed_set = set()

    for value in speed.values():
        speed_set.add(value)

    print(list(speed_set))
    ```

    Neste exercício, para iluminar os valores duplicados, utilizei o `set`. Percorri os valores do dicionário e adicionei-os ao `set`, naturalmente o set não irá considerar valores repetidos. Por fim, converti o `set` de volta para uma lista e imprimi o resultado.

13. [ex13.py](Exercicios/basico/ex13.py)

    **Calcule o valor mínimo, valor máximo, valor médio e a mediana da lista gerada na célula abaixo**

    ```python
    import random 
    # amostra aleatoriamente 50 números do intervalo 0...500
    random_list = random.sample(range(500),50)
    ```

    ```python
    import random

    def mediana(list):
        n = len(list)

        if len(list) % 2 == 0:
            a = list[n // 2 - 1]
            b = list[n // 2]
            return (a + b) / 2
        else:
            return list[n // 2]

    def media(list):
        n = len(list)
        return sum(list) / n

    def valor_maximo(list):
        return max(list)

    def valor_minimo(list):
        return min(list)

    random_list = random.sample(range(500), 50)
    random_list.sort()

    mediana = mediana(random_list)
    media = media(random_list)
    max = valor_maximo(random_list)
    min = valor_minimo(random_list)

    print(f"Media: {media}, Mediana: {mediana}, Mínimo: {min}, Máximo: {max}")
    ```

    Para cada estatística, criei uma função que calcular o valor desejado (dada qualquer lista de números).

    A função `mediana(list)` calcula a mediana da lista, verificando se o tamanho da lista (que já é recebida ordenada) é par ou ímpar. Assim, retorna-se o valor central ou a média dos dois valores centrais.

    A função `media(list)` calcula a média da lista, somando todos os valores e dividindo pelo tamanho da lista.

    As funções `valor_maximo(list)` e `valor_minimo(list)` utilizam as funções nativas do Python para obter o valor máximo e mínimo da lista, respectivamente.

    Por fim, armazeno e imprimo os resultados formatados.

14. [ex14.py](Exercicios/basico/ex14.py)

    **Imprima a lista abaixo de trás para frente.**

    **`a = [1, 0, 2, 3, 5, 8, 13, 21, 34, 55, 89]`**

    ```python
    a = [1, 0, 2, 3, 5, 8, 13, 21, 34, 55, 89]

    a.reverse()

    print(a)
    ```

    Resolvi este exercício utilizando o método `reverse()` da lista, que inverte a ordem dos elementos da lista. É uma solução simples e com métodos nativos do Python.

</details>


<details>
<summary><h3>:open_file_folder: Python - Avançado I</h3></summary>

#### **Resumo**
Estes exercícios são voltados para a prática de conceitos de Programação Orientada a Objetos. 

#### **Exercícios**

15. [ex15.py](Exercicios/avancado_1/ex15.py)

    **Implemente duas classes, Pato e Pardal , que herdam de uma superclasse chamada Passaro as habilidades de voar e emitir som.**

    **Contudo, tanto Pato quanto Pardal devem emitir sons diferentes (de maneira escrita) no console, conforme o modelo a seguir.**

    **Imprima no console exatamente assim:**
    ```
        Pato
        Voando...
        Pato emitindo som...
        Quack Quack
        Pardal
        Voando...
        Pardal emitindo som...
        Piu Piu
    ```

    ```python
    class Passaro:
        def voar(self):
            print(f"{type(self).__name__}")
            print("Voando...")

        def emitir_som(self):
            print(f"{type(self).__name__} emitindo som...")


    class Pardal(Passaro):
        def emitir_som(self):
            super().emitir_som()
            print("Piu Piu")


    class Pato(Passaro):
        def emitir_som(self):
            super().emitir_som()
            print("Quack Quack")


    pato = Pato()
    pato.voar()
    pato.emitir_som()

    pardal = Pardal()
    pardal.voar()
    pardal.emitir_som()
    ```

    Neste exercício, defini uma superclasse `Passaro`, com os métodos `voar` e `emitir_som`. As classes `Pato` e `Pardal` herdam de `Passaro`. Ambas as classes herdam o método `voar`, e sobrescrevem o método `emitir_som`, com uma chamada ao método da superclasse para imprimir o nome da classe, reutilizando o código, e na sequência imprimindo o som específico de cada pássaro.

16. [ex16.py](Exercicios/avancado_1/ex16.py)

    **Crie uma classe chamada Pessoa, com um atributo privado chamado nome (declarado internamente na classe como __nome) e um atributo público de nome id.**

    **Adicione dois métodos à classe, sendo um para definir o valor de __nome e outro para retornar o valor do respectivo atributo.**

    **Lembre-se que o acesso ao atributo privado deve ocorrer somente através dos métodos definidos, nunca diretamente. Você pode alcançar este comportamento através do recurso de properties do Python.**

    ```python
    class Pessoa:
        def __init__(self, id):
            self.id = id
            self.__nome = None

        @property
        def nome(self):
            return self.__nome

        @nome.setter
        def nome(self, novo_nome):
            self.__nome = novo_nome


    pessoa = Pessoa(0)
    pessoa.nome = "Fulano de tal"
    print(pessoa.nome)
    ```

    No python, trabalhar com atributos/métodos privados é um pouco mais complexo e "menos direto" do que em outras linguagem. Entretante, dando uma pesquisada nas properties, consegui implementar os getters e setters de forma que o acesso ao atributo privado `__nome` seja passe pelos métodos `nome` e `nome.setter`, respectivamente.

17. [ex17.py](Exercicios/avancado_1/ex17.py)

    **Crie uma classe `Calculo` que contenha um método que aceita dois parâmetros, X e Y, e retorne a soma dos dois. Nessa mesma classe, implemente um método de subtração, que aceita dois parâmetros, `X` e `Y`, e retorne a subtração dos dois (resultados negativos são permitidos).**

    **Utilize `x = 4`, `y = 5`.**

    ```python
    class Calculo:
        def __init__(self, X, Y):
            self.X = X
            self.Y = Y

        def soma(self):
            print(f"Somando: {self.X}+{self.Y} = {self.X + self.Y}")

        def subtrai(self):
            print(f"Subtraindo: {self.X}-{self.Y} = {self.X - self.Y}")


    calc = Calculo(4, 5)

    calc.soma()
    calc.subtrai()
    ```

    Exercício bem simples, criei a classe `Calculo` com os métodos `soma` e `subtrai`, que recebem os valores de `X` e `Y` no construtor. Os métodos utilizam uma "f-string" para calcular e imprimir o resultado da operação.

18. [ex18.py](Exercicios/avancado_1/ex18.py)

    **Crie uma classe `Ordenadora` que contenha um atributo `listaBaguncada` e que contenha os métodos `ordenacaoCrescente` e `ordenacaoDecrescente`.**

    **Instancie um objeto chamado crescente dessa classe `Ordenadora` que tenha como `listaBaguncada` a lista `[3,4,2,1,5]` e instancie um outro objeto, decrescente dessa mesma classe com uma outra `listaBaguncada` sendo `[9,7,6,8]`.**

    **Para o primeiro objeto citado, use o método `ordenacaoCrescente` e para o segundo objeto, use o método `ordenacaoDecrescente`.**

    ```python
    class Ordenadora:
        def __init__(self, listaBaguncada):
            self.listaBaguncada = listaBaguncada

        def ordenacaoCrescente(self):
            self.listaBaguncada.sort()
            return self.listaBaguncada

        def ordenacaoDecrescente(self):
            self.listaBaguncada.sort()
            self.listaBaguncada.reverse()
            return self.listaBaguncada


    obj1 = Ordenadora([3, 4, 2, 1, 5])
    obj2 = Ordenadora([9, 7, 6, 8])


    print(obj1.ordenacaoCrescente())

    print(obj2.ordenacaoDecrescente())
    ```

    Neste exercício, criei a classe `Ordenadora` com o atributo `listaBaguncada` e os métodos `ordenacaoCrescente` e `ordenacaoDecrescente`. O método `ordenacaoCrescente` utiliza o método `sort()` da lista para ordenar e retornar uma lista com os elementos em ordem crescente, enquanto o método `ordenacaoDecrescente` também utiliza o `sort()`, mas inverte a lista após a ordenação para obter a ordem decrescente.

    Por fim, duas instâncias da classe são criadas com as listas requisitadas, e os métodos são chamados para imprimir a primeira lista em ordem crescente e a segunda em ordem decrescente.


19. [ex19.py](Exercicios/avancado_1/ex19.py)

    **Crie uma classe `Avião` que possua os atributos modelo, `velocidade_maxima`, `cor` e `capacidade`.**

    **Defina o atributo cor de sua classe , de maneira que todas as instâncias de sua classe avião sejam da cor `“azul”`.**

    **Após isso, a partir de entradas abaixo, instancie e armazene em uma lista 3 objetos da classe `Avião`.**

    **Ao final, itere pela lista imprimindo cada um dos objetos no seguinte formato:**

    **`“O avião de modelo “x” possui uma velocidade máxima de “y”, capacidade para “z” passageiros e é da cor “w”`.**

    **Sendo x, y, z e w cada um dos atributos da classe `Avião`.****

    ```python
    class Aviao:
        def __init__(self, modelo, velocidade_maxima, capacidade):
            self.modelo = modelo
            self.velocidade_maxima = velocidade_maxima
            self.capacidade = capacidade
            self.cor = "azul"

        def __str__(self):
            return f"O avião de modelo {self.modelo} possui uma velocidade máxima de {self.velocidade_maxima}, capacidade para {self.capacidade} passageiros e é da cor {self.cor}."


    avioes = []

    avioes.append(Aviao(modelo="BOEING456", velocidade_maxima=1500, capacidade=400))
    avioes.append(Aviao(modelo="Embraer Praetor 600", velocidade_maxima=863, capacidade=14))
    avioes.append(Aviao(modelo="Antonov An-2", velocidade_maxima=258, capacidade=12))

    for aviao in avioes:
        print(aviao)
    ```

    Mais um exercício de POO. Criei a classe `Aviao` com os atributos `velocidade_maxima`, `capacidade` e `cor`. 
    
    O atributo `cor` é definido como "azul" no construtor, garantindo que todas as instâncias da classe tenham essa cor.

    Aqui faço uso do método `__str__` para definir como a instância da classe deve ser representada como string. Isso facilita muito a impressão dos objetos da classe de uma forma mais sucinta para a aceitação do exercício na Udemy.

    Por fim, crio uma lista de aviões, faço a instanciação de três objetos da classe `Aviao` e adiciono-os a lista. 
    
    Assim, itero sobre a lista de aviões para imprimir cada avião.

</details>

<details>
<summary><h3>:open_file_folder: Python - Avançado II</h3></summary>

#### **Resumo**
Os exercícios desta seção são voltados para a manipulação/leitura de arquivos e alguns conceitos de programação funcional (high order functions, lambdas, etc).

#### **Exercícios**

20. [ex20.py](Exercicios/avancado_2/ex20.py)

    **Você está recebendo um arquivo contendo 10.000 números inteiros, um em cada linha. Utilizando lambdas e high order functions, apresente os 5 maiores valores pares e a soma destes.**

    **Você deverá aplicar as seguintes funções no exercício:**
    - **map**
    - **filter**
    - **sorted**
    - **sum**

    **Seu código deverá exibir na saída (simplesmente utilizando 2 comandos `print()`):**
    - **a lista dos 5 maiores números pares em ordem decrescente;**
    - **a soma destes valores.**

    ```python
    # Leitura // Limpeza
    with open("number.txt", "r") as file:
        num_list = list(map(lambda x: int(x.strip()), file))

    # Filtragem
    num_list = filter(lambda x: x % 2 == 0, num_list)

    # Ordena
    num_list = sorted(num_list)
    top_5 = num_list[-5:]

    # Ordem decrescente
    top_5.reverse()
    print(top_5)

    # Soma
    print(sum(top_5))
    ```

    Neste exercício, primeiro leio o arquivo `number.txt`. Neste arquivo, cada linha contém um número inteiro, porém com um espaço (`" "`) após cada número, antes da quebra de linha.

    Assim, utilizo o `map` para converter cada linha em um inteiro, removendo o espaço extra com o método `strip()`.

    Em seguida, utilizo o `filter` com uma função lambda para criar uma lista filtrada contendo apenas os números pares.

    Na sequência, ordeno a lista filtrada e seleciono os 5 maiores números pares utilizando o slicing `[-5:]`.

    Para exibir os números em ordem decrescente, utilizo o método `reverse()`. E, por fim, imprimo a lista dos 5 maiores números pares e a soma desses valores utilizando a função `sum()`.

    Essa abordagem é bem funcional, trabalhando sempre em cima da mesma lista, fazendo transformações sobre ela. Embora novas listas sejam criadas, para tornar o código mais legível.

21. [ex21.py](Exercicios/avancado_2/ex21.py)

    **Utilizando high order functions, implemente o corpo da função conta_vogais. O parâmetro de entrada será uma string e o resultado deverá ser a contagem de vogais presentes em seu conteúdo.**

    **É obrigatório aplicar as seguintes funções:**
    - **len**
    - **filter**
    - **lambda**

    **Desconsidere os caracteres acentuados. Eles não serão utilizados nos testes do seu código.**

    ```python
    def conta_vogais(texto: str) -> int:
        vogais = {"a", "e", "i", "o", "u"}

        texto_filtrado = filter(lambda char: char.lower() in vogais, texto)

        texto_filtrado = list(texto_filtrado)

        print(texto_filtrado)

        return len(texto_filtrado)
    ```

    Neste exercício, criei a função `conta_vogais` que recebe uma string como parâmetro. Crio um *set* `vogais` contendo as vogais (minúsculas). Após isso, utilizo a função `filter` com uma função lambda para filtrar os caracteres da string que são vogais. Para isso, pego cada caracter da string, converto para minúsculo e verificado se ele está presente no conjunto `vogais`. Caso esteja, ele é mantido na lista filtrada.

    Em seguidaa, converto o resultado do `filter` em uma lista e conto o número de vogais utilizando a função `len()`.

22. [ex22.py](Exercicios/avancado_2/ex22.py)

    **A função `calcula_saldo` recebe uma lista de tuplas, correspondendo a um conjunto de lançamentos bancários. Cada lançamento é composto pelo seu valor (sempre positivo) e pelo seu tipo (C - crédito ou D - débito).** 

    **Abaixo apresentando uma possível entrada para a função.**

    **`lancamentos = [(200,'D'),(300,'C'),(100,'C')]`**

    **A partir dos lançamentos, a função deve calcular o valor final, somando créditos e subtraindo débitos. Na lista anterior, por exemplo, teríamos como resultado final 200.**

    **Além de utilizar lambdas, você deverá aplicar, obrigatoriamente, as seguintes funções na resolução:**
    - **reduce (módulo functools)**
    - **map**

    ```python
    from functools import reduce

    def calcula_saldo(lancamentos) -> float:
        values = map(lambda lanc: lanc[0] if lanc[1] == "C" else -lanc[0], lancamentos)

        return reduce(lambda a, b: a + b, values)


    lancamentos = [(200, "D"), (300, "C"), (100, "C")]


    print(calcula_saldo(lancamentos))
    ```

    Neste exercício, criei a função `calcula_saldo()` que recebe uma lista de tuplas representando os lançamentos bancários.
    
    Utilizando a função `map`, aplico uma função lambda que verifica o tipo de cada lançamento. Se for um crédito (`C`), adiciona o valor; se for um débito (`D`), adiciona o valor negativo.

    Na sequência, utilizo a função `reduce` para somar todos os valores resultantes do `map`, obtendo o saldo final.

23. [ex23.py](Exercicios/avancado_2/ex23.py)



    **A função `calcular_valor_maximo` deve receber dois parâmetros, chamados de `operadores` e `operandos`. Em `operadores`, espera-se uma lista de caracteres que representam as operações matemáticas suportadas (`+`, `-`, `/`, `*`, `%`), as quais devem ser aplicadas à lista de operadores nas respectivas posições. Após aplicar cada operação ao respectivo par de operandos, a função deverá retornar o maior valor dentre eles.**

    **Veja o exemplo:**

    ```
    Entrada

    operadores = ['+','-','*','/','+']
    operandos  = [(3,6), (-7,4.9), (8,-8), (10,2), (8,4)]
    ```

    - **Aplicar as operações aos pares de operandos: `[ 3+6 , -7-4.9, 8*-8 , 10/2 , 8+4 ]`**

    - **Obter o maior dos valores: 12**

    **Na resolução da atividade você deverá aplicar as seguintes funções:**

    - **`max`**
    - **`zip`**
    - **`map`**

    ```python
    def calcular_valor_maximo(operadores, operandos) -> float:
        ops = {
            "+": (lambda x, y: x + y),
            "-": (lambda x, y: x - y),
            "/": (lambda x, y: x / y),
            "*": (lambda x, y: x * y),
            "%": (lambda x, y: x % y),
        }

        return max(map(lambda op: ops[op[0]](*op[1]), zip(operadores, operandos)))


    operadores = ["+", "-", "*", "/", "+"]
    operandos = [(3, 6), (-7, 4.9), (8, -8), (10, 2), (8, 4)]

    print(calcular_valor_maximo(operadores, operandos))
    ```

    Para resolver isso, utilizei uma função que cria um dicionário, mapeando cada símbolo de operador para uma função lambda que realiza a operação correspondente.

    Desta forma, utilizo a função `zip` para combinar as listas de operadores e operandos, criando pares de cada operador com seu respectivo par de operandos. `(+, (3, 6)), (-, (-7, 4.9)), ...`.

    Pego cada tupla gerada pelo `zip` e aplico a operação presente no dicionário `ops`, utilizando o operador como chave para acessar a função lambda correspondente e aplicando-a aos operandos, utilizando o `map`.

    Ao final deste mapping, utilizo a função `max` para encontrar o maior valor dentre os resultados das operações.


24. [ex24.py](Exercicios/avancado_2/ex24.py)

    **Um determinado sistema escolar exporta a grade de notas dos estudantes em formato CSV. Cada linha do arquivo corresponde ao nome do estudante, acompanhado de 5 notas de avaliação, no intervalo [0-10]. É o arquivo estudantes.csv de seu exercício.**


    **Precisamos processar seu conteúdo, de modo a gerar como saída um relatório em formato textual contendo as seguintes informações:**
    - **Nome do estudante**
    - **Três maiores notas, em ordem decrescente**
    - **Média das três maiores notas, com duas casas decimais de precisão**

    **O resultado do processamento deve ser escrito na saída padrão (print), ordenado pelo nome do estudante e obedecendo ao formato descrito a seguir:**


    **`Nome: <nome estudante> Notas: [n1, n2, n3] Média: <média>`**

    Exemplo:

        Nome: Maria Luiza Correia Notas: [7, 5, 5] Média: 5.67
        Nome: Maria Mendes Notas: [7, 3, 3] Média: 4.33

    **Em seu desenvolvimento você deverá utilizar lambdas e as seguintes funções:**
    - **round**
    - **map**
    - **sorted**


    ```python
    with open("estudantes.csv", "r") as file:
        input = file.read()

    estudantes = input.strip().splitlines()

    estudantes = map(lambda E: E.split(","), estudantes)

    # ('Estudante', [nota1, nota2, nota3, ..., notaN])
    estudantes = map(lambda E: (E[0], list(map(int, E[1:]))), estudantes)

    # ('Estudante', [maiorNota1, maiorNota2, maiorNota3])
    estudantes = map(lambda E: (E[0], sorted(E[1], reverse=True)[:3]), estudantes)

    # ('Estudante', [maiorNota1, maiorNota2, maiorNota3], media)
    estudantes = map(lambda E: (E[0], E[1], round(sum(E[1]) / 3, 2)), estudantes)

    estudantes = sorted(estudantes, key=lambda E: E[0])

    for estudante in estudantes:
        print(f"Nome: {estudante[0]} Notas: {estudante[1]} Média: {estudante[2]}")
    ```

    Este acabou ficando um pouco mais complexo, mas tentei seguir bastante o paradigma funcional. Realizo a leitura do arquivo `estudantes.csv` e separo as linhas em uma lista. Neste exercício, fui trabalhando sobre a mesma lista de estudantes, realizando transformações sucessivas e manipulando a estrutura de listas e tuplas para resolver o problema (aprendi isso com Elixir, e embora não tenha o pattern matching, achei interessante fazer assim).
    
    1. Pego cada linha, separo pelo `,` e transformo em uma lista de strings.
    2. Transformo a lista de strings em uma tupla, onde o primeiro elemento é o nome do estudante (`E[0]`) e o segundo elemento é uma lista de notas convertidas para inteiros (todos os demais itens, ou `E[1:]`).
    3. Ordeno (`sorted()`) as notas em ordem decrescente e pego apenas as 3 maiores notas (com o slicing `[:3]`).
    4. Calculo a média das 3 maiores notas, arredondando para duas casas decimais com a função `round()`.
    5. Ordeno a lista de estudantes pelo nome, utilizando a função `sorted()`
    6. Itero sobre a lista de estudantes e imprimo o resultado formatado.

25. [ex25.py](Exercicios/avancado_2/ex25.py)

    **Você foi encarregado de desenvolver uma nova feature para um sistema de gestão de supermercados. O analista responsável descreveu o requisito funcional da seguinte forma:**

    **Para realizar um cálculo de custo, o sistema deverá permitir filtrar um determinado conjunto de produtos, de modo que apenas aqueles cujo valor unitário for superior à média deverão estar presentes no resultado. Vejamos o exemplo:**

    ### Conjunto de produtos (entrada):

    ```
    Arroz: 4.99
    Feijão: 3.49
    Macarrão: 2.99
    Leite: 3.29
    Pão: 1.99
    ```

    ### Produtos com valor acima da média:

    ```
    Arroz: 4.99
    Feijão: 3.49
    ```

    **Observe que estamos definindo a assinatura de uma função como parte de sua resposta. Você não pode mudá-la, apenas codificar seu corpo. O parâmetro `conteudo` é um dicionário cuja chave contém o nome do produto e o valor, o respectivo preço (ponto flutuante).**

    ### Observe um exemplo de valor para `conteudo`:

    ```python
    {
        "arroz": 4.99,
        "feijão": 3.49,
        "macarrão": 2.99,
        "leite": 3.29,
        "pão": 1.99
    }
    ```

    ### O retorno da função obrigatoriamente deve ser uma lista.

    **Cada elemento da lista é uma tupla em que:**
    - **a primeira posição contém o nome do produto**
    - **a segunda, o respectivo preço**

    ### Veja um exemplo de retorno:

    ```python
    [
        ('feijão', 3.49),
        ('arroz', 4.99)
    ]
    ```

    **Importante: O retorno da função deve estar ordenado pelo preço do item (ordem crescente)**.

    ```python
    from functools import reduce

    def maiores_que_media(conteudo: dict) -> list:
        soma = reduce(lambda soma, item: soma + item[1], conteudo.items(), 0)
        media = soma / len(conteudo)

        result = filter(lambda item: item[1] > media, conteudo.items())
        result = sorted(result, key=lambda item: item[1])

        return list(result)

    produtos = {"arroz": 4.99, "feijão": 3.49, "macarrão": 2.99, "leite": 3.29, "pão": 1.99}

    maiores_que_media(produtos)
    ```

    Apesar do grande enunciado, esse exercício é simples. Primeiro, utilizo a função `reduce` para calcular a soma dos preços dos produtos. Onde `soma` é o acumulador e `item[1]` é o preço do atual produto. A soma inicia em 0.

    Após isso, calculo a média dividindo a soma pelo número de produtos (`len(conteudo)`). 

    Em seguida, utilizo a função `filter` para obter uma lista apenas com os produtos cujo preço é maior que a média calculada. 
    
    Por fim, essa lista é retornada, sendo ordenada pelo seu preço (`item[1]`) utilizando a função `sorted`.


26. [ex26.py](Exercicios/avancado_2/ex26.py)

    **Generators são poderosos recursos da linguagem Python. Neste exercício, você deverá criar o corpo de uma função, cuja assinatura já consta em seu arquivo de início (`def pares_ate(n:int):`).**

    **O objetivo da função pares_ate é retornar um generator para os valores pares no intervalo `[2,n]` . Observe que `n` representa o valor do parâmetro informado na chamada da função.**

    ```python
    def pares_ate(n: int):
        return (i for i in range(2, n + 1, 2))
    ```

    Exercício simples para fechar com chave de ouro. 
    
    A função `pares_ate` recebe um número inteiro `n` e retorna um generator que produz os números pares no intervalo de 2 até `n`, inclusive. Utilizo a função `range`, partindo do 2 (para respeitar o intervalo definido no enunciado), com o passo 2 para gerar apenas os números pares.

    Se o usuário informar um número menor que 2, o retorno é um generator não produzirá nenhum valor, pois não há números pares nesse intervalo.

    Se o usuário informar 2, o retorno será um generator que produzirá apenas o número 2.

    Se o usuário informar 7, por exemplo, o retorno será um generator que produzirá os números 2, 4 e 6. `(2, 7 + 1, 2)` = `[Início: 2, Fim: 8 (não inclusive), Passo: +2]` = `[2,4,6]`.


</details>

<details>
<summary><h3>:open_file_folder: Python - ETL</h3></summary>

### **Resumo**
Neste exercício, devemos ler um arquivo `.csv` contendo informações sobre atores. Com isto, aplicamos alguns fundamentos de ETL (Extract-Transform-Load) utilizando apenas o **Python puro**, sem bibliotecas.

O objetivo é extrair os dados do arquivo, realizar o seu processamento e utilizá-los para gerar arquivos `.txt` com as respostas para as perguntas solicitadas.

#### Sobre a Entrada:
O arquivo [`atores.csv`](Exercicios/etl/data/actors.csv) contém informações sobre atores, com as seguintes colunas:

- **Actor**: Nome do ator;
- **Total Gross**: Receita bruta de bilheteria doméstica, em milhões de dólares, de todos os filmes do ator;
- **Number of Movies**: Número de filmes em que o ator participou;
- **Average per Movie**: Corresponde à bilheteria bruta dividida pelo número de filmes;
- **#1 Movie**: Filme de maior receita bruta em que o ator participou;
- **Gross**: Receita bruta de bilheteria doméstica, em milhões de dólares, do filme de maior receita;

### **Resolução**

#### Organização do Código
O código está de acordo com a seguinte estrutura:
```plaintext
etl/
├── data/
│   └── actors.csv
│   └── etapa-1.txt
│   └── etapa-2.txt
│   └── etapa-3.txt
│   └── etapa-4.txt
│   └── etapa-5.txt
├── logs/
│   └── {date}.log
├── script/
│   └── csv_reader.py
│   └── etl_script.py
```

Onde:


- [`data/`](Exercicios/etl/data/) contém os arquivos de entrada e saída do ETL;
- [`logs/`](Exercicios/etl/logs/) contém os arquivos de log do script ETL;
- [`script/`](Exercicios/etl/script) contém os scripts Python que realizam a leitura do CSV e o ETL.


#### Explicação da Abordagem Adotada


Apesar de ser apenas um exercício, e não o desafio da sprint, ainda quis aplicar alguns conceitos de ETL usando alguns recursos do Python que foram vistos no  'Python 3 - Curso Completo do Básico ao Avançado'. Dessa forma, fiz um pequeno exercício de tentar criar:
- Uma classe para ler o CSV, extraindo os dados para diferentes formatos do python (list, dict...) e servindo como uma solução reutilizável para diferentes cenários.
- Uma estrutura de diretórios organizada para os arquivos de entrada e saída do ETL, além de um diretório para os logs do script (neste caso, apenas o leitor de CSV gera logs, mas poderia ter feito isso com o script de ETL também).
- Um script de ETL que utiliza a classe de leitura do CSV para extrair os dados, processá-los e gerar os arquivos de saída com as respostas para as perguntas solicitadas. 


#### Explicação do Script

##### CSVReader

Como não podíamos utilizar as bibliotecas de python, sobretudo a `csv`, pensei em criar minha própria classe para ler o CSV.

O script [`csv_reader.py`](Exercicios/etl/script/csv_reader.py) contém a classe `CSVReader`, que é responsável por ler o arquivo CSV e extrair os dados. Utilizei essa classe para "brincar" com alguns conceitos e builtins do Python. Por exemplo, os métodos `__enter__` e `__exit__` para sobrescrever o comportamento do gerenciador de contexto (`with`) para controlar a abertura e fechamento, além de incluir funcionalidades adjacentes à estas, do arquivo CSV.

A utilização do decorator `@log` permite que o método `log` receba outras funções como parâmetro, junto com os argumentos e o retorno da função, e registre essas informações em um arquivo de log. Isso é útil para rastrear e manter um registro das operações realizadas pelo script.

Acabou não ficando tão completa pois não dei utilidade à todas suas funcionalidades (como calcular o tamanho do arquivo, por exemplo), mas ainda assim, é uma classe que eventualmente pode ser reutilizada em outros cenários.

Vale lembrar que estou, dentro desse arquivo, utilizando algumas importações de módulos, como o `io` e o `datetime`. Porém, nenhuma destas bibliotecas realiza a leitura ou escrita dos arquivos. Apenas uso elas para obter extrair algumas informações de sistema operacional (tamanho do arquivo e data/hora) para conseguir incluir as funcionalidades adicionais que mencionei. Acredito que isso não fere o enunciado do exercício, já que não estou utilizando nenhuma biblioteca para ler, parsear ou escrever os arquivos CSV.

Só pra ressaltar, existia uma leve "sujeira" no arquivo CSV de entrada, onde o nome do ator era "Robert Downey, Jr", com as aspas duplas e vírgula. Isso causou um pouco de dor de cabeça para utilizar os métodos de string do Python, já que a vírgula é o separador do CSV.

##### ETL Script

O script [`etl_script.py`](Exercicios/etl/script/etl_script.py) é o responsável por realizar o ETL propriamente dito. Ele utiliza a classe `CSVReader` para ler o arquivo CSV e extrair os dados. Em seguida, processa esses dados para gerar os arquivos de saída com as respostas para as perguntas solicitadas.

O arquivo [`actors.csv`](Exercicios/etl/data/actors.csv) é lido pela classe `CSVReader` e armazeada em uma lista de dicionários, onde cada dicionário representa uma linha do CSV, com os nomes das colunas como chaves e os valores correspondentes como valores. Essa abordagem facilita e deixa o acesso aos dados muito mais intuitivo e legível. Ao ler `nome = actors["Actor"]`, você sabe exatamente o que está acessando, sem se preocupar com índices ou posições.

Para cada pergunta solicitada, criei uma função específica que processa os dados e retorna o resultado desejado. Essas funções são chamadas no script principal, e os resultados são formatados e escritos nos arquivos de saída correspondentes. 

O script processa os dados para responder às seguintes perguntas:

1. Ator/Atriz com **maior quantidade de filmes** e a respectiva quantidade.

    R: Faço uma abordagem mais funcional, apenas pego todos os atores e utilizo a função `max`, na coluna `Number of Movies`, para retornar apenas o ator com a maior quantidade de filmes. 

    Depois, fica fácil acessar o nome do ator e a quantidade de filmes, já que o retorno da função `max` é um dicionário com os dados do ator.

    ```python
    def actors_with_most_movies(actors: list) -> dict:
        return max(actors, key=lambda actor: actor["Number of Movies"])
    ```

2. Média de receita de bilheteria bruta dos principais filmes, considerando todos os atores. **(Média da coluna Gross)**

    R: Apenas realizo a soma de todos os campos `Gross` de todos os atores e divido pelo número total de atores.

    ```python
    def calculate_average_gross(actors: list) -> float:
        return sum(actor["Gross"] for actor in actors) / len(actors)
    ```


3. Ator/Atriz com a maior média de bilheteria bruta por filme. **(coluna Average Per Movie)**

    R: Este é mais um que está praticamente resolvido. Cada ator possui o campo `Average per Movie`, que já é a média de bilheteira bruta por filme. Assim, basta utilizar a função `max`, utilizando essa coluna em questão, para retornar o ator com a maior média.

    ```python
    def calculate_most_avg_per_movie(actors: list) -> dict:
        return max(actors, key=lambda actor: actor["Average per Movie"])
    ```


4. Aparições dos filmes como principais filmes de cada ator/atriz. **(coluna #1 Movie)**

    R: Para resolver isso, criei uma função que cria um dicionário que registra a quantidade de vezes que cada filme aparece. Esse dicionário é construído iterando sobre a lista de atores e contando quantas vezes cada filme aparece na coluna `#1 Movie`.

    Se o filme não etiver no dicionário (primeira aparição), adiciono o nome do filme (`#1 Movie`) como chave e o valor 1. Se já estiver no dicionário, incremento o seu contador.

    Ao final, apenas retorno o dicionário resultante, que contém os filmes como chaves e a quantidade de vezes que cada filme foi o principal filme de algum ator/atriz como valor.

    ```python
    def most_common_movie(actors: list) -> dict:
        movie_counts = {}
        for actor in actors:
            movie = actor["#1 Movie"]
            if movie not in movie_counts:
                movie_counts[movie] = 1
            else:
                movie_counts[movie] += 1

        return movie_counts
    ```

5. Lista de atores/atrizes ordenada pela receita bruta de bilheteria de seus filmes **(coluna Total Gross)** em ordem decrescente.

    R: Esta parece ser a forma de ordenação padrão do arquivo CSV, já que a coluna `Total Gross` é a primeira coluna (sem contar o nome do ator, que não está ordenada). Para obter este resultado, utilizo a função `sorted` com uma função lambda que ordena os atores pela coluna `Total Gross` em ordem decrescente. 

    Depois disso, basta iterar sobre a lista ordenada e retornar a lista de atores com o nome e a receita bruta total.


    ```python
    def total_gross_actors_rank(actors: list) -> list:
        return sorted(actors, key=lambda actor: (-actor["Total Gross"], actor["Actor"]))
    ```


</details>


## :mortar_board: Certificados

<img src="Certificados/certificado_python_bas-ao-avanc.jpg" width="500"/>
<br>
<br>



<p align="center"> <sub>Feito por Rafael Ferrão • Atualizado em 27/07/2025</sub> </p>