# Álgebra Linear Computacional — Questão 5

## Reflexão ortogonal de um vetor n-dimensional

**Objetivo:** implementar `imagem_espelhada(v, a, b)` para refletir o vetor coluna real `v` em um plano que contém a origem, gerado por dois vetores coluna linearmente independentes `a` e `b`.

## Fundamentação matemática

Seja $S$ o espaço gerado pelos vetores $a$ e $b$, e seja $`A=[a\;b]\in\mathbb{R}^{n\times 2}`$. A projeção ortogonal de $v$ sobre $S$ é $p=Ac$, em que $c$ resolve o problema de mínimos quadrados:

```math
\min_{c\in\mathbb{R}^2}\left\Vert Ac-v\right\Vert_2.
```

A ortogonalidade do resíduo exige $A^T(v-Ac)=0$. Como as colunas de $A$ são independentes, temos:

```math
A^TAc=A^Tv,\qquad c=(A^TA)^{-1}A^Tv.
```

Logo, $p=A(A^TA)^{-1}A^Tv$. A reflexão mantém a parte paralela $p$ e inverte a componente ortogonal $v-p$:

```math
v'=p-(v-p)=2p-v.
```

Consequentemente, a matriz da transformação é

```math
R=2A(A^TA)^{-1}A^T-I_n.
```

## Implementação computacional

O código utiliza `numpy.linalg.lstsq` para encontrar os coeficientes de mínimos quadrados diretamente, evitando formar a inversa ou as equações normais durante o cálculo numérico. Os geradores são reescalados por suas maiores componentes absolutas, preservando o espaço gerado. A função valida formato, dimensão, valores finitos, entradas reais e posto numérico igual a dois. O retorno mantém o formato `(n, 1)` e não é arredondado.

## Exemplo: plano inclinado

```math
v=\begin{bmatrix}1\\2\\2\end{bmatrix},\quad a=\begin{bmatrix}1\\0\\1\end{bmatrix},\quad b=\begin{bmatrix}1\\1\\0\end{bmatrix}.
```

A combinação $c_1a+c_2b=(c_1+c_2,c_2,c_1)^T$ satisfaz $x=y+z$. Portanto o plano não coincide com o plano coordenado $xy$.

A matriz geradora e os produtos necessários são:

```math
A=\begin{bmatrix}1&1\\0&1\\1&0\end{bmatrix},\qquad A^TA=\begin{bmatrix}2&1\\1&2\end{bmatrix},\qquad A^Tv=\begin{bmatrix}3\\3\end{bmatrix}.
```

Resolvendo as equações normais para fins de demonstração manual:

```math
\begin{bmatrix}2&1\\1&2\end{bmatrix}\begin{bmatrix}c_1\\c_2\end{bmatrix}=\begin{bmatrix}3\\3\end{bmatrix}\quad\Rightarrow\quad c_1=c_2=1.
```

Assim, a projeção ortogonal é

```math
p=a+b=\begin{bmatrix}2\\1\\1\end{bmatrix}.
```

O resultado da reflexão é

```math
v'=2\begin{bmatrix}2\\1\\1\end{bmatrix}-\begin{bmatrix}1\\2\\2\end{bmatrix}=\boxed{\begin{bmatrix}3\\0\\0\end{bmatrix}}.
```

Verificação: $v-p=(-1,1,1)^T$ é perpendicular a ambos os geradores. As normas de $v$ e $v'$ são iguais a 3 e o ponto médio de ambos é $p$.

![Representação tridimensional do exemplo em um plano inclinado](exemplo.png)

## Execução

Em um terminal aberto na pasta do projeto, com Python 3 e pip instalados:

```bash
python -m pip install -r requirements.txt
python imagem_espelhada.py
```

Saída esperada (arredondamento apenas na exibição):

```text
Vetor original:
[[1]
 [2]
 [2]]
Vetor espelhado (exibição com 10 casas):
[[3.]
 [0.]
 [0.]]
```

Para gerar novamente a figura e executar os testes:

```bash
python grafico.py
python -m unittest -v teste_reflexao
```

Os testes incluem conservação da norma, dupla reflexão, ortogonalidade, pontos fixos do plano e rejeição de entradas inválidas, com casos de dimensão 2, 3, 4 e 10. Em duas dimensões, geradores independentes ocupam todo o espaço e a reflexão é a identidade.

## Arquivos

- `imagem_espelhada.py`: função solicitada e exemplo executável.
- `grafico.py`: código de geração da figura.
- `exemplo.png`: gráfico do exemplo.
- `teste_reflexao.py`: testes automatizados.
- `requirements.txt`: dependências utilizadas.
