"""Conservative, source-linked verbalization for the first STEM pilot."""

from __future__ import annotations

from typing import Literal


class UnsupportedExpression(ValueError):
    """Raised when an expression is outside the tested pilot subset."""


_VERBALIZATIONS = {
    "1/(x+y)": "One divided by the quantity x plus y, end quantity.",
    "x^(a+b)": "x raised to the power a plus b, end power.",
    "-3.2 × 10^-6": "Negative three point two times ten raised to negative six.",
    "9.81 m/s²": "Nine point eight one metres per second squared.",
    "5.0 ± 0.2 mm": "Five point zero plus or minus zero point two millimetres.",
    "∂h/∂t + ∂(hu)/∂x = 0": (
        "Partial derivative of h with respect to t, plus partial derivative "
        "of the product h times u with respect to x, equals zero."
    ),
    "∫_0^T f(t) dt": (
        "Integral from zero to capital T of f of t, with respect to t."
    ),
    "∇ · u = 0": "Divergence of u equals zero.",
    "Re = ρUL/μ": (
        "R e equals the product rho times capital U times capital L, "
        "divided by mu."
    ),
    "p < 10^-3": "p is less than ten raised to negative three.",
}

ContextName = Literal[
    "fluid_mechanics",
    "classical_mechanics",
    "linear_algebra",
    "pure_math",
    "chemistry",
    "biology",
]

_CONTEXTUAL_VERBALIZATIONS: dict[ContextName, dict[str, str]] = {
    "fluid_mechanics": {
        "Re = ρUL/μ": (
            "Reynolds number, R e, equals rho, the fluid density, times U, "
            "the characteristic velocity, times L, the characteristic length, "
            "divided by mu, the dynamic viscosity."
        ),
    }
    ,
    "classical_mechanics": {
        "F = ma": "Force F equals mass m times acceleration a.",
        "p = mv": "Linear momentum p equals mass m times velocity v.",
    },
    "linear_algebra": {
        "v = v₁ i + v₂ j + v₃ k": (
            "Vector v equals v sub one times i, the first standard basis vector, "
            "plus v sub two times j, the second standard basis vector, plus v sub "
            "three times k, the third standard basis vector."
        ),
    },
    "pure_math": {
        "a · b = |a||b| cos θ": (
            "The dot product of a and b equals the magnitude of a times the "
            "magnitude of b times the cosine of theta."
        ),
    },
    "chemistry": {
        "c = n/V": (
            "Molar concentration c equals amount of substance n divided by "
            "volume V."
        ),
        "n = m/M": "Amount of substance n equals mass m divided by molar mass M.",
        "A = εlc": (
            "Absorbance A equals molar absorptivity epsilon times path length l "
            "times concentration c."
        ),
    },
    "biology": {
        "dN/dt = rN": (
            "The population growth rate, d N by d t, equals intrinsic growth "
            "rate r times population N."
        ),
        "v = Vmax [S]/(Km + [S])": (
            "Reaction rate v equals maximum rate V max times substrate "
            "concentration S, divided by Michaelis constant K m plus substrate "
            "concentration S."
        ),
    },
}


def normalize_expression(
    expression: str, *, context: ContextName | None = None
) -> str:
    """Return the tested spoken form for one exact expression.

    Exact matching is intentional for the first pilot. It prevents an
    untested expression from being silently given a potentially wrong meaning.
    """

    key = expression.strip()
    if context is not None:
        try:
            return _CONTEXTUAL_VERBALIZATIONS[context][key]
        except KeyError:
            if context not in _CONTEXTUAL_VERBALIZATIONS:
                raise ValueError(f"Unsupported verbalization context: {context!r}")
            raise UnsupportedExpression(
                f"Expression is not defined for context {context!r}: {expression!r}"
            )
    try:
        return _VERBALIZATIONS[key]
    except KeyError as exc:
        raise UnsupportedExpression(
            f"Expression is outside the tested pilot subset: {expression!r}"
        ) from exc


def supported_expressions() -> tuple[str, ...]:
    """Return the expressions covered by the tested pilot subset."""

    return tuple(_VERBALIZATIONS)
