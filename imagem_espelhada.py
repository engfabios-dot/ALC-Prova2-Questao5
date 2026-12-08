"""Questão 5 — Reflexão ortogonal de vetores reais em um plano."""
import numpy as np


def imagem_espelhada(v, a, b):
    """Reflete v no plano gerado por a e b, todos de formato (n, 1)."""
    entradas = [np.asarray(x) for x in (v, a, b)]
    if any(np.iscomplexobj(x) for x in entradas):
        raise ValueError('Os vetores devem ser reais.')
    v, a, b = [np.asarray(x, dtype=float) for x in entradas]
    if any(x.ndim != 2 or x.shape[1] != 1 for x in (v, a, b)):
        raise ValueError('Os argumentos devem ser vetores coluna (n, 1).')
    if v.shape != a.shape or v.shape != b.shape or v.shape[0] < 2:
        raise ValueError('Os vetores devem ter a mesma dimensão n >= 2.')
    if not all(np.isfinite(x).all() for x in (v, a, b)):
        raise ValueError('Os elementos devem ser finitos.')

    # A possui os dois vetores geradores como colunas.
    A = np.hstack((a, b))
    # Normalização por coluna para reduzir diferenças de escala.
    escalas = np.max(np.abs(A), axis=0)
    if np.any(escalas == 0):
        raise ValueError('Os geradores não podem ser nulos.')
    A = A / escalas

    # Resolve min ||A c - v||_2 sem formar a inversa de A.T @ A.
    c, _, posto, _ = np.linalg.lstsq(A, v, rcond=None)
    if posto != 2:
        raise ValueError('Os geradores devem ser numericamente independentes.')
    p = A @ c
    # Preserva a projeção e inverte a componente ortogonal.
    return 2 * p - v


if __name__ == '__main__':
    v = np.array([[1], [2], [2]])
    a = np.array([[1], [0], [1]])
    b = np.array([[1], [1], [0]])
    resultado = imagem_espelhada(v, a, b)
    print('Vetor original:')
    print(v)
    print('Vetor espelhado (exibição com 10 casas):')
    print(np.round(resultado, 10) + 0.0)
