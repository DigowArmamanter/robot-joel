import unittest
from pid import PID


class TestPID(unittest.TestCase):
    def test_proporsional(self):
        self.assertAlmostEqual(PID(2.0).update(10, 4, 0.1), 12.0)

    def test_integral(self):
        pid = PID(0.0, ki=1.0)
        pid.update(2, 0, 0.5)
        self.assertAlmostEqual(pid.update(2, 0, 0.5), 2.0)


if __name__ == "__main__":
    unittest.main()
