"""Instructor-only implementation of Problem 3(a) and 3(b)."""

import numpy as np


def fit_polynomial(design_matrix, labels):
    """Solve each training-label column in the raw Legendre basis by SVD."""
    design_matrix = np.asarray(design_matrix, dtype=np.float64)
    labels = np.asarray(labels, dtype=np.float64)
    if design_matrix.ndim != 2 or labels.ndim not in (1, 2):
        raise ValueError("Expected a 2-D design and 1-D or 2-D labels.")
    if design_matrix.shape[0] != labels.shape[0]:
        raise ValueError("Design and labels must have the same sample count.")
    if design_matrix.shape[0] < design_matrix.shape[1]:
        raise ValueError("Problem 3 requires n >= K+1.")
    coefficients, _, rank, _ = np.linalg.lstsq(design_matrix, labels, rcond=None)
    if rank != design_matrix.shape[1]:
        raise ValueError("The sampled Legendre design is not full column rank.")
    return coefficients


def population_error(coefficients, target_coefficients):
    """E_out = sum_q (w_q - a_q/C_Q)^2/(2q+1), with zero padding."""
    coefficients = np.asarray(coefficients, dtype=np.float64)
    target_coefficients = np.asarray(target_coefficients, dtype=np.float64)
    if coefficients.ndim not in (1, 2) or coefficients.ndim != target_coefficients.ndim:
        raise ValueError("Both inputs must be 1-D, or both must be 2-D.")
    scalar = coefficients.ndim == 1
    w = coefficients[:, None] if scalar else coefficients
    truth = target_coefficients[:, None] if scalar else target_coefficients
    if w.shape[1] != truth.shape[1]:
        raise ValueError("Each fitted column needs a corresponding target column.")
    degree_count = max(w.shape[0], truth.shape[0])
    residual = np.zeros((degree_count, w.shape[1]), dtype=np.float64)
    residual[:w.shape[0]] += w
    residual[:truth.shape[0]] -= truth
    risk = np.sum(residual**2 / (2*np.arange(degree_count)[:, None]+1), axis=0)
    return float(risk[0]) if scalar else risk
