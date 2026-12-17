import unittest

from voxaxiom.normalize import (
    UnsupportedExpression,
    normalize_expression,
    supported_expressions,
)


class NormalizeExpressionTests(unittest.TestCase):
    def test_supported_examples_have_explicit_verbalizations(self):
        self.assertEqual(len(supported_expressions()), 10)
        self.assertEqual(
            normalize_expression("1/(x+y)"),
            "One divided by the quantity x plus y, end quantity.",
        )
        self.assertIn("negative six", normalize_expression("-3.2 × 10^-6"))
        self.assertIn("partial derivative", normalize_expression("∂h/∂t + ∂(hu)/∂x = 0"))

    def test_matching_ignores_outer_whitespace(self):
        self.assertEqual(
            normalize_expression("  ∇ · u = 0  "),
            "Divergence of u equals zero.",
        )

    def test_unsupported_expression_fails_loudly(self):
        with self.assertRaisesRegex(UnsupportedExpression, "outside the tested pilot"):
            normalize_expression("sqrt(x + y)")

    def test_fluid_mechanics_context_names_reynolds_number_symbols(self):
        spoken = normalize_expression("Re = ρUL/μ", context="fluid_mechanics")
        self.assertIn("Reynolds number", spoken)
        self.assertIn("fluid density", spoken)
        self.assertIn("characteristic velocity", spoken)
        self.assertIn("dynamic viscosity", spoken)

    def test_context_is_opt_in(self):
        literal = normalize_expression("Re = ρUL/μ")
        contextual = normalize_expression("Re = ρUL/μ", context="fluid_mechanics")
        self.assertNotEqual(literal, contextual)

    def test_domain_contexts_name_symbols_without_global_assumptions(self):
        self.assertIn("mass m", normalize_expression("F = ma", context="classical_mechanics"))
        self.assertIn("standard basis vector", normalize_expression("v = v₁ i + v₂ j + v₃ k", context="linear_algebra"))
        self.assertIn("Molar concentration", normalize_expression("c = n/V", context="chemistry"))
        self.assertIn("population", normalize_expression("dN/dt = rN", context="biology"))

    def test_context_does_not_fallback_to_literal_or_guess(self):
        with self.assertRaisesRegex(UnsupportedExpression, "not defined for context"):
            normalize_expression("m", context="chemistry")


if __name__ == "__main__":
    unittest.main()
