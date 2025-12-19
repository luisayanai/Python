import unittest
import main

class TestGuessingGame(unittest.TestCase):
    def test_correct_input(self):
        result = main.run_guess(2,2)
        self.assertTrue(result)
    
    def test_wrong_input(self):
        result = main.run_guess(3,2)
        self.assertFalse(result)

    def test_wrong_input_number(self):
        result = main.run_guess(11,2)
        self.assertFalse(result)


if __name__ == '__main__':
    unittest.main()