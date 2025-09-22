import unittest
from src.agent import Agent

class TestAgent(unittest.TestCase):
    def setUp(self):
        self.agent = Agent()

    def test_generate_parser(self):
        bank_name = "TestBank"
        parser_code = self.agent.generate_parser(bank_name)
        self.assertIn("def parse(pdf_path: str) -> pd.DataFrame", parser_code)

    def test_self_correction(self):
        bank_name = "FaultyBank"
        initial_attempt = self.agent.generate_parser(bank_name)
        self.agent.run_tests(initial_attempt)
        self.assertTrue(self.agent.self_corrected)

    def test_cli_argument_parsing(self):
        args = self.agent.parse_cli_arguments(["--target", "TestBank"])
        self.assertEqual(args.target, "TestBank")

if __name__ == '__main__':
    unittest.main()