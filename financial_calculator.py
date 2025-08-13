from __future__ import annotations
from typing import Tuple, List
import math

import numpy as np
import sympy as sp

# -----------------------------
# Annuity (monthly vs. continuous)
# -----------------------------

def fv_annuity_monthly(payment: float, annual_rate: float, months: int) -> float:
    """Future value of an annuity with monthly contributions and monthly compounding.
    payment: contribution per month
    annual_rate: nominal yearly rate as decimal (e.g. 0.06)
    months: total number of months
    """
    if months <= 0:
        return 0.0
    r_m = annual_rate / 12.0
    if abs(r_m) < 1e-12:
        return float(payment * months)
    fv = payment * ((1 + r_m) ** months - 1) / r_m
    return float(fv)


def fv_annuity_continuous(contribution_per_year: float, annual_rate: float, years: float) -> float:
    """Future value of a continuously funded annuity with continuous compounding.
    contribution_per_year: continuous contribution rate per year (currency/year)
    annual_rate: continuous compounding rate (decimal)
    years: time in years
    Formula: FV = (C/r) * (e^{r t} - 1)
    """
    if years <= 0:
        return 0.0
    r = annual_rate
    if abs(r) < 1e-12:
        return float(contribution_per_year * years)
    fv = (contribution_per_year / r) * (math.exp(r * years) - 1.0)
    return float(fv)


# -----------------------------
# Mortgage monthly payment
# -----------------------------

def mortgage_monthly_payment(principal: float, annual_rate: float, years: float) -> float:
    """Monthly mortgage payment for fixed-rate mortgage.
    principal: loan amount
    annual_rate: nominal yearly rate as decimal
    years: loan term in years
    """
    n = int(round(12 * years))
    if n <= 0:
        raise ValueError("years must be > 0")
    i = annual_rate / 12.0
    if abs(i) < 1e-12:
        return float(principal / n)
    m = principal * (i * (1 + i) ** n) / ((1 + i) ** n - 1)
    return float(m)


# -----------------------------
# Retirement balance estimation
# -----------------------------

def retirement_balance(initial: float, annual_rate: float, monthly_contrib: float, years: float, continuous: bool = False) -> float:
    """Estimate retirement investment balance after 'years'.
    - initial: initial principal
    - annual_rate: decimal
    - monthly_contrib: contribution each month
    - years: years invested
    - continuous: if True, uses continuous compounding and continuous contribution approximation
    """
    t = float(years)
    if t <= 0:
        return float(initial)

    if continuous:
        # Lump sum with continuous compounding: P * e^{rt}
        fv_lump = initial * math.exp(annual_rate * t)
        # Approximate monthly_contrib as continuous contribution rate C per year = monthly_contrib * 12
        C = monthly_contrib * 12.0
        fv_ann = fv_annuity_continuous(C, annual_rate, t)
        return float(fv_lump + fv_ann)
    else:
        # Discrete monthly compounding
        n = int(round(t * 12))
        i = annual_rate / 12.0
        fv_lump = initial * (1 + i) ** n
        fv_ann = fv_annuity_monthly(monthly_contrib, annual_rate, n)
        return float(fv_lump + fv_ann)


# -----------------------------
# Time to double
# -----------------------------

def time_to_double_discrete(annual_rate: float, comp_per_year: int = 1) -> float:
    """Years to double with discrete compounding.
    comp_per_year: number of compounding periods per year (1 for annual, 12 for monthly)
    """
    m = float(comp_per_year)
    if annual_rate <= -1:
        raise ValueError("annual_rate must be > -1")
    if abs(annual_rate) < 1e-12:
        return math.inf
    return math.log(2.0) / (m * math.log(1.0 + annual_rate / m))


def time_to_double_continuous(annual_rate: float) -> float:
    """Years to double with continuous compounding: t = ln 2 / r"""
    r = annual_rate
    if abs(r) < 1e-12:
        return math.inf
    return math.log(2.0) / r


# -----------------------------
# Logarithmic equations solver
# -----------------------------

def solve_log_equation(equation_str: str, var: str = 'x') -> List[sp.Expr]:
    """Solve a logarithmic equation given as string, e.g. 'log(x,10) + log(x-1,10) = 1' or 'ln(x) = 2'.
    Supports log base via log(expr, base) and natural log ln(expr) or log(expr) for ln.
    Returns a list of solutions (may be empty)."""
    x = sp.symbols(var)
    # Map 'ln' to sympy log
    eq_processed = equation_str.replace('ln', 'log')
    if '=' in eq_processed:
        left, right = eq_processed.split('=', 1)
        eq = sp.Eq(sp.sympify(left), sp.sympify(right))
    else:
        # Treat as expression == 0
        eq = sp.Eq(sp.sympify(eq_processed), 0)
    sols = sp.solve(eq, x)
    # Filter domain: logs require positive arguments and base > 0, != 1 (SymPy usually handles, but we ensure real roots)
    real_sols: List[sp.Expr] = []
    for s in sols:
        if s.is_real is False:
            continue
        real_sols.append(sp.simplify(s))
    return real_sols


# -----------------------------
# Scientific notation convertors
# -----------------------------

def to_scientific(value: float, sig: int = 6) -> Tuple[float, int, str]:
    """Convert value to scientific notation: returns (mantissa, exponent, formatted_str).
    formatted like 'm × 10^e' with mantissa rounded to 'sig' significant digits."""
    if value == 0:
        return 0.0, 0, f"0"
    exp = int(math.floor(math.log10(abs(value))))
    mant = value / (10 ** exp)
    fmt = f"{mant:.{sig-1}g} × 10^{exp}"
    return float(mant), exp, fmt


def from_scientific(mantissa: float, exponent: int) -> float:
    return float(mantissa * (10 ** exponent))


__all__ = [
    'fv_annuity_monthly', 'fv_annuity_continuous',
    'mortgage_monthly_payment',
    'retirement_balance',
    'time_to_double_discrete', 'time_to_double_continuous',
    'solve_log_equation',
    'to_scientific', 'from_scientific',
]
