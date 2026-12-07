## Grupo 9 - 26.2 - Programação Dinâmica
## Alunos
|Matrícula | Aluno |
| -- | -- |
| 232003652 | João Paulo Barbosa Pereira Nunes |
| 251023184 | João Pedro da Nóbrega Souza Cordeiro |

## Sobre o projeto
A aplicação permite fornecer entradas, executar os algoritmos e visualizar seus resultados. As recorrências e as complexidades também estão disponíveis na interface.
### Algoritmos disponíveis
- **Problema dos Selos (troco mínimo):** encontra a menor quantidade de selos para formar um valor-alvo e apresenta um gráfico dos subproblemas.
- **Weighted Interval Scheduling:** seleciona intervalos não sobrepostos para maximizar o peso total e destaca a solução no cronograma.
- **Subsequência Comum Mais Longa (LCS):** encontra uma subsequência comum a duas strings e exibe a tabela de programação dinâmica.
- **Bellman-Ford:** calcula caminhos mínimos em grafos direcionados, aceita pesos negativos e detecta ciclos negativos alcançáveis.

---
[Clique aqui para assistir ao vídeo de apresentação do projeto](https://youtu.be/OvlZPBT4vj4)
## Screenshots
Aba problema dos Selos
![Print-1](prints/print1.png)
---
Aba weighted interval scheduling
![Print-2](prints/print2.png)
---
Aba sub-sequência
![Print-3](prints/print3.png)
---
Aba Bellman-Ford
![Print-4](prints/print4.png)
---
Exemplo de aba complexidade
![Print-5](prints/print5.png)
---
Grafo com Bellman-Ford aplicado
![Print-6](prints/print6.png)
---
## Instalação

**Tecnologias utilizadas:**
- Python 3.10 ou superior
- Streamlit;
- Matplotlib.
- Make (para execução automatizada)

As dependências estão disponíveis no arquivo `requirements.txt`.
### Como executar
#### 1. Clonar o repositório
```bash
git clone https://github.com/projeto-de-algoritmos-2026/G9_Programacao_Dinamica_PA_26.2.git
cd G9_Programacao_Dinamica_PA_26.2
```
#### 2. Criar o ambiente virtual
```bash
python3 -m venv .venv
```
No Linux ou macOS:
```bash
source .venv/bin/activate
```
No Windows:
```bash
.venv\Scripts\activate
```
#### 3. Instalar as dependências
```bash
pip install -r requirements.txt
```
#### 4. Executar a aplicação
```bash
streamlit run app.py
```
Após a execução, a aplicação estará disponível no navegador pelo endereço:
```text
http://localhost:8501
```
Também é possível executar imediatamente utilizando o comando:
```bash
make
```
diretamente na raiz do repositório.

## Uso
Com a aplicação aberta em [http://localhost:8501](http://localhost:8501), escolha uma das abas e informe os dados nos campos. Clique no botão correspondente para executar o algoritmo. Os exemplos já vêm preenchidos e podem ser usados diretamente; cada aba também oferece a formulação matemática e a complexidade do algoritmo.
### Problema dos Selos
Informe os valores dos selos separados por vírgula e o valor-alvo. Clique em **Calcular Selos** para ver a quantidade mínima, a combinação encontrada e um gráfico com os resultados para os valores intermediários. Os valores dos selos devem ser inteiros positivos.
### Weighted Interval Scheduling
Informe um intervalo por linha no formato `início, fim, peso` e clique em **Otimizar Agendamento**. A aplicação mostra o peso máximo total, os intervalos selecionados e um cronograma que destaca a solução. O tempo de término de cada intervalo deve ser maior que o início.
### Subsequência Comum Mais Longa (LCS)
Digite as duas sequências e clique em **Encontrar LCS**. O resultado inclui o tamanho e a subsequência comum mais longa, além da tabela de programação dinâmica em forma de mapa de calor.
### Bellman-Ford
Informe os vértices separados por vírgula, as arestas no formato `origem, destino, peso`, e os vértices de origem e destino. Clique em **Executar Bellman-Ford** para ver as distâncias, o menor caminho até o destino e a visualização do grafo. Pesos negativos são aceitos; se houver um ciclo negativo alcançável a partir da origem, a aplicação informa que não há solução finita.

## Outros
### Funcionalidades
- Problema dos Selos (Troco Mínimo);
- Weighted Interval Scheduling;
- Subsequência Comum Mais Longa (LCS);
- Algoritmo de Bellman-Ford.

### Estrutura do projeto
```text
.
├── algorithms/
│   ├── bellman_ford.py
│   ├── selos.py
│   ├── subsequencia.py
│   └── weighted_interval.py
│
├── prints/
│   └── print(1-6).py
│
├── tests/
│   └── test_algorithms.py
│
├── app.py
├── requirements.txt
└── Makefile
```

### Comandos do Makefile
| Comando | Descrição |
| --- | --- |
| `make` ou `make all` | Executa a aplicação (`run`). |
| `make venv` | Cria `.venv` se o ambiente ainda não existir. |
| `make install` | Cria o ambiente virtual, se necessário, e instala as dependências. |
| `make run` | Instala as dependências e inicia a aplicação. É possível escolher outro arquivo com `make run APP=outro_arquivo.py`. |
| `make test` | Executa os testes de algoritmos. |