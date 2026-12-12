"""Instructor implementation of HW2, Problem 2(b).

X: (n, d), one_hot: (n, K), theta: (d, K).
The last column of X is a constant feature. There is no separate bias b.
Training uses the analytic gradient from Problem 2(a), not autodiff.
"""

import numpy as np


def softmax(logits):
    """Return stable row-wise probabilities for an (n, K) score matrix."""
    shifted = logits - np.max(logits, axis=1, keepdims=True)
    exp_scores = np.exp(shifted)
    return exp_scores / np.sum(exp_scores, axis=1, keepdims=True)


def cross_entropy(logits, one_hot):
    """Mean unregularized cross-entropy, evaluated stably from logits."""
    shifted = logits - np.max(logits, axis=1, keepdims=True)
    log_probs = shifted - np.log(np.exp(shifted).sum(axis=1, keepdims=True))
    return float(-np.sum(one_hot * log_probs) / logits.shape[0])


def gradient(theta, X, one_hot):
    """Analytic gradient: X.T @ (Q - Y) / n, with shape (d, K)."""
    return X.T @ (softmax(X @ theta) - one_hot) / X.shape[0]


def gd_step(theta, learning_rate, grad_fn):
    """One full-batch GD update."""
    return theta - learning_rate * grad_fn(theta)


def momentum_step(theta, previous, learning_rate, beta, grad_fn):
    """Polyak momentum, with the gradient evaluated at current theta."""
    return theta - learning_rate * grad_fn(theta) + beta * (theta - previous)


def nesterov_step(theta, previous, learning_rate, k, grad_fn):
    """Lecture AGD: k=1,...,T; first extrapolation coefficient is zero.

    w_k = theta_k + (k-1)/(k+2) * (theta_k - theta_{k-1})
    theta_{k+1} = w_k - learning_rate * grad(w_k)
    """
    lookahead = theta + (k - 1) / (k + 2) * (theta - previous)
    return lookahead - learning_rate * grad_fn(lookahead)
