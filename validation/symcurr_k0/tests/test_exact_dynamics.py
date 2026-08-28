from fractions import Fraction as F
import importlib.util
from pathlib import Path
import unittest


CODE = Path(__file__).parents[1] / "code" / "exact_dynamics.py"


def load_module(testcase):
    testcase.assertTrue(CODE.exists(), "exact dynamics implementation missing in RED phase")
    spec = importlib.util.spec_from_file_location("symcurr_exact", CODE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class ExactDynamicsTests(unittest.TestCase):
    def test_two_sample_words_are_one_cyclic_class(self):
        p = load_module(self)
        self.assertEqual(p.cyclic_class((0, 1)), p.cyclic_class((1, 0)))

    def test_three_samples_have_two_noncyclic_classes(self):
        p = load_module(self)
        self.assertNotEqual(p.cyclic_class((0, 1, 2)), p.cyclic_class((0, 2, 1)))
        classes = {p.cyclic_class(word) for word in p.all_permutations(3)}
        self.assertEqual(len(classes), 2)

    def test_phase_intertwining_is_exact(self):
        p = load_module(self)
        state = p.make_state([F(1), F(2)], [(F(1),), (F(-1),)], [F(1), F(2)])
        data = [((F(-1),), F(0)), ((F(1),), F(1)), ((F(0),), F(-1))]
        word = (0, 1, 2)
        first = p.sample_step(state, data[word[0]], F(1, 8))[0]
        left = p.epoch(first, data, p.rotate(word, 1), F(1, 8))[0]
        right_epoch = p.epoch(state, data, word, F(1, 8))[0]
        right = p.sample_step(right_epoch, data[word[0]], F(1, 8))[0]
        self.assertEqual(left, right)

    def test_identical_neurons_are_invariant_at_width_two_and_three(self):
        p = load_module(self)
        for width in (2, 3):
            state = p.symmetric_state(F(1, 2), (F(1),), F(1), width)
            out, _ = p.sample_step(state, ((F(1),), F(0)), F(1, 4))
            self.assertTrue(p.is_symmetric(out))

    def test_exact_gate_equality_uses_zero_derivative(self):
        p = load_module(self)
        state = p.make_state([F(1)], [(F(1),)], [F(-1)])
        out, audit = p.sample_step(state, ((F(1),), F(7)), F(1, 2))
        self.assertEqual(audit["preactivations"], (F(0),))
        self.assertEqual(audit["gates"], (0,))
        self.assertEqual(out, state)

    def test_fixed_gate_control_matches_without_crossing_and_differs_at_crossing(self):
        p = load_module(self)
        stable = p.make_state([F(1)], [(F(0),)], [F(1)])
        data = [((F(0),), F(0)), ((F(1),), F(0))]
        native, _, audits = p.epoch(stable, data, (0, 1), F(1, 16))
        gates = tuple(a["gates"] for a in audits)
        fixed = p.epoch(stable, data, (0, 1), F(1, 16), forced_itinerary=gates)[0]
        self.assertEqual(native, fixed)

        crossing = p.make_state([F(1)], [(F(1),)], [F(-1, 2)])
        witness = [((F(1),), F(2)), ((F(0),), F(0))]
        native_cross = p.epoch(crossing, witness, (0, 1), F(1))[0]
        fixed_cross = p.epoch(crossing, witness, (0, 1), F(1),
                              forced_itinerary=((1,), (0,)))[0]
        self.assertNotEqual(native_cross, fixed_cross)

    def test_functional_specialization_is_permutation_invariant(self):
        p = load_module(self)
        data = [((F(-1),), F(1)), ((F(1),), F(1))]
        specialized = p.make_state([F(1), F(1)], [(F(-1),), (F(1),)], [F(0), F(0)])
        swapped = p.permute_neurons(specialized, (1, 0))
        self.assertTrue(p.functionally_specialized(specialized, data))
        self.assertTrue(p.functionally_specialized(swapped, data))
        collapsed = p.symmetric_state(F(1), (F(1),), F(0), 2)
        self.assertFalse(p.functionally_specialized(collapsed, data))


if __name__ == "__main__":
    unittest.main()

