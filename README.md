# Softwares Álgebra Linear
Softwares desenvolvidos para a disciplina de Álgebra Linear na faculdade.

Alunos: Gabriel Braga, João Paulo Dias, Jean Kaio, Kairo Nogueira e Samuel Ícaro.

## Como executar

Antes de você clonar o repositório, certifique de ter instalado o poetry (gerenciador de pacotes python), caso não tenha verifique na [Documentação Poetry](https://python-poetry.org/docs/). Assim que você tiver instalado o poetry, pode fazer `git clone` no repositório. 

Em seguida instale as dependências que estão listadas nos arquivos `poetry.lock` e `pyproject.toml` através de:
```
> poetry install
# Caso dê algum problema na instalação, tente o comando abaixo
> poetry install --no-root
```

## Trabalho 1: Software de Transformações Lineares
```
> poetry run python3 main.py
```
- Pedir do usuário a quantidade do pontos que a Figura irá ter.
- Inserir os pontos.
- Mostrar a Figura.
- Disponibilizar as opções de transformação (Rotação, Escala e Reflexão)
- Transformação múltiplas
- Reversão de transformação

<p align="center">
  <img src="/imagens_exemplos/trabalho1.PNG" alt="Imagem do Trabalho 1" title="Interface do Software 1" width="600" height="600" />
</p>

## Trabalho 2: Software de Soma das Áreas de Triângulos
```
> poetry run python3 main2.py
```
- Pede do usuário o número de triângulos.
- Insira as coordenadas de cada triângulo.
- Mostra os triângulos e informa a área total (somatória das áreas dos triângulos).

<p align="center">
  <img src="/imagens_exemplos/trabalho2.PNG" alt="Imagem do Trabalho 2" title="Interface do Software 2" width="600" height="600" />
</p>

## Trabalho 3: Software de Regressões
```
> poetry run python3 main3.py
```
- Pede do usuário o número de pontos.
- Pede o nome da função e a variável independente. Ex: função: f(x) e variável x.
- Insira os pares: x e y.
- Mostra o gráfico dos pontos.
- Opções de Regressão Linear: 
  - Linear Simples.
  - Regressão Quadrática.
  - Regressão Exponencial.
- Mostra o gráfico dos pontos e o gráfico fruto da regressão.
- Mostra a equação:
  - Ex: f(x) = a+bx
  - Ex: f(x) = a+bx+cx2
  - Ex: f(x) = a.ebx
- Permite utilizar o modelo encontrado.

<p align="center">
  <img src="/imagens_exemplos/trabalho3.PNG" alt="Imagem do Trabalho 3" title="Interface do Software 3" width="600" height="600" />
</p>
