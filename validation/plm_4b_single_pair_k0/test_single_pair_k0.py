import unittest
from fractions import Fraction as F

from single_pair_k0 import (
    active_large_branches,
    allocate_walsh_bands,
    class_inventory,
    common_reference_equal,
    gram_matrix,
    is_tag_free,
    finite_mixture_chi_square,
    likelihood_energy,
    raw_family,
    raw_q_family,
    walsh_table,
    zero_budget_legal,
)


class WalshAndSupportTests(unittest.TestCase):
    def test_exact_walsh_gram_and_disjoint_bands(self):
        allocation = allocate_walsh_bands({"P": 2, "O": 2, "M": 1, "ab": 2})
        self.assertEqual(allocation["support_size"], 8)
        used = allocation["bands"]
        flattened = [j for band in used.values() for j in band]
        self.assertEqual(len(flattened), len(set(flattened)))
        table = walsh_table(allocation["m"], flattened)
        gram = gram_matrix(table)
        self.assertEqual(gram, [[F(int(i == j)) for j in range(7)] for i in range(7)])

    def test_component_independent_support_and_tag_mutation(self):
        uniform = tuple(F(1, 8) for _ in range(8))
        self.assertTrue(is_tag_free({name: uniform for name in ("q", "P", "O", "ab", "M")}))
        tagged = {name: uniform for name in ("q", "P", "O", "ab", "M")}
        tagged["M"] = (F(1),) + tuple(F(0) for _ in range(7))
        self.assertFalse(is_tag_free(tagged))


class ClassAndBudgetTests(unittest.TestCase):
    def test_union_inventory_and_complexity_inflation_mutation(self):
        inv = class_inventory(p_p=3, p_o=5, p_m=2, p_ab=97)
        self.assertEqual(inv["outcome_size"], 1 + 4 * 3 + 2 * 2)
        self.assertEqual(inv["propensity_size"], 1 + 2 * 5 + 2 * 2)
        self.assertNotIn("ab", inv["outcome_public_bands"])
        self.assertNotIn("ab", inv["propensity_public_bands"])
        self.assertTrue(inv["outcome_count_gate"])
        self.assertTrue(inv["propensity_count_gate"])

        inflated = class_inventory(p_p=3, p_o=5, p_m=2, p_ab=97, mutate_include_ab=True)
        self.assertFalse(inflated["outcome_count_gate"])
        self.assertFalse(inflated["propensity_count_gate"])

    def test_zero_budget_gate(self):
        zero = ((F(0), F(0)),)
        nontrivial = ((F(0), F(0)), (F(1), F(-1)))
        self.assertTrue(zero_budget_legal(zero))
        self.assertFalse(zero_budget_legal(nontrivial))

    def test_all_n_and_small_budget_activation(self):
        self.assertEqual(active_large_branches(1, F(1), F(1), F(1), F(1)), set())
        self.assertEqual(active_large_branches(16, F(0), F(0), F(0), F(0)), set())
        # q=1/4 at n=16; s,t below q and p=1-style empty dictionaries.
        self.assertEqual(active_large_branches(16, F(1, 8), F(1, 8), F(1, 8), F(1, 8)), set())
        active = active_large_branches(16, F(1), F(1), F(1), F(1))
        self.assertEqual(active, {"P", "O", "ab", "M"})


class ExactRawLawTests(unittest.TestCase):
    def test_each_nonparametric_family_has_exact_common_reference(self):
        for name in ("P", "O", "ab", "M"):
            fam = raw_family(name)
            self.assertTrue(common_reference_equal(fam), name)
            for label in (0, 1):
                for sign in (-1, 1):
                    masses = fam[(label, sign)]
                    self.assertEqual(sum(masses.values(), F(0)), F(1), name)
                    self.assertTrue(all(x > 0 for x in masses.values()), name)

    def test_exact_likelihood_distance_with_p_equals_one(self):
        for name in ("P", "O", "ab", "M"):
            fam = raw_family(name)
            for label in (0, 1):
                energy = likelihood_energy(fam, label)
                self.assertGreaterEqual(energy, F(0), name)
                chi2 = finite_mixture_chi_square(energy, n_samples=2, p=1)
                self.assertLess(chi2, F(1, 16), name)

    def test_q_witness_uses_same_three_point_support(self):
        fam = raw_q_family(n=1)
        self.assertEqual(set(fam[-1]), set(fam[1]))
        self.assertEqual(sum(fam[-1].values(), F(0)), F(1))
        self.assertEqual(sum(fam[1].values(), F(0)), F(1))
        self.assertTrue(all(x > 0 for x in fam[-1].values()))
        self.assertTrue(all(x > 0 for x in fam[1].values()))
        self.assertEqual(fam["energy"], F(1, 64))


if __name__ == "__main__":
    unittest.main(verbosity=2)
