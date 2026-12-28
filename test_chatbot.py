import unittest
from chatbot import get_answer, get_questions

class FAQTest(unittest.TestCase):
    def test_all_examples(self):
        for question in get_questions():
            self.assertNotIn("Sorry", get_answer(question))
    def test_case_and_punctuation(self):
        self.assertEqual(get_answer("   WHERE IS THE LIBRARY??  "), "It is at the university building.")
    def test_old_typo(self):
        self.assertEqual(get_answer("what are college timmings?"), "College starts at 9am and ends at 4pm.")
    def test_unknown(self):
        self.assertIn("Sorry", get_answer("What is the bus fare?"))
    def test_empty(self):
        self.assertEqual(get_answer("   "), "Please enter a question.")

if __name__ == "__main__":
    unittest.main()
