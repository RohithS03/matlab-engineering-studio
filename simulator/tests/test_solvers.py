import unittest
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from solvers import (
    solve_rk4,
    solve_heat_equation,
    solve_wave_equation,
    solve_statistics,
    solve_reliability,
    solve_markov,
    solve_optimization
)

class MATLABStudioSolversTests(unittest.TestCase):

    def test_rk4_solver(self):
        res = solve_rk4("y * (1 - 2*x)", 0.0, 1.0, 1.0, 0.1)
        self.assertEqual(len(res['x']), 11)
        self.assertEqual(len(res['k_table']), 10)
        self.assertTrue(abs(res['y_num'][-1] - res['y_exact'][-1]) < 0.01)

    def test_heat_equation(self):
        res = solve_heat_equation(1.0, 0.2, 20, 100, 0.01)
        self.assertTrue(res['is_stable'])
        self.assertTrue('STABLE SOLUTION' in res['status_msg'])

    def test_wave_equation(self):
        res = solve_wave_equation(1.0, 1.0, 20, 100, 1.0)
        self.assertTrue(res['is_stable'])
        self.assertTrue('STABLE WAVE' in res['status_msg'])

    def test_statistics(self):
        x = [10, 20, 30, 40, 50]
        res = solve_statistics(x)
        self.assertEqual(res['mean'], 30.0)
        self.assertEqual(res['median'], 30.0)

    def test_reliability(self):
        intervals = [100, 200, 300]
        frequencies = [10, 20, 10]
        res = solve_reliability(intervals, frequencies)
        self.assertEqual(res['mttf'], 200.0)

    def test_markov(self):
        P = [[0.7, 0.3], [0.4, 0.6]]
        res = solve_markov(P)
        self.assertTrue(res['is_valid'])
        self.assertEqual(len(res['stationary_vector']), 2)

    def test_optimization(self):
        res = solve_optimization(3.0, 5.0, is_max=True)
        self.assertEqual(res['optimal']['z'], 50.0)

if __name__ == '__main__':
    unittest.main()
