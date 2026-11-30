
import unittest

from aiproject import interpret_command


class TestCommandInterpreter(unittest.TestCase):
    """Test keyboard and voice command interpretation."""

    def test_store_command(self):
        self.assertEqual(interpret_command("1"), "store")
        self.assertEqual(
            interpret_command("Jarvis store document"), "store"
        )

    def test_import_command(self):
        self.assertEqual(interpret_command("2"), "import")
        self.assertEqual(
            interpret_command("Jarvis import file"), "import"
        )

    def test_list_command(self):
        self.assertEqual(interpret_command("3"), "list")
        self.assertEqual(
            interpret_command("Jarvis list documents"), "list"
        )

    def test_select_command(self):
        self.assertEqual(interpret_command("4"), "select")
        self.assertEqual(
            interpret_command("Jarvis select document"), "select"
        )

    def test_show_command(self):
        self.assertEqual(interpret_command("5"), "show")
        self.assertEqual(
            interpret_command("Jarvis show document"), "show"
        )

    def test_read_command(self):
        self.assertEqual(interpret_command("6"), "read")
        self.assertEqual(
            interpret_command("Jarvis read"), "read"
        )

    def test_delete_command(self):
        self.assertEqual(interpret_command("7"), "delete")
        self.assertEqual(
            interpret_command("Jarvis delete document"), "delete"
        )

    def test_status_command(self):
        self.assertEqual(interpret_command("8"), "status")
        self.assertEqual(
            interpret_command("Jarvis status"), "status"
        )

    def test_help_command(self):
        self.assertEqual(interpret_command("9"), "help")
        self.assertEqual(
            interpret_command("Jarvis help"), "help"
        )

    def test_exit_command(self):
        self.assertEqual(interpret_command("0"), "exit")
        self.assertEqual(interpret_command("exit"), "exit")
        self.assertEqual(interpret_command("quit"), "exit")
        self.assertEqual(interpret_command("Jarvis exit"), "exit")

    def test_case_insensitivity(self):
        self.assertEqual(
            interpret_command("JARVIS LIST DOCUMENTS"), "list"
        )

    def test_whitespace_handling(self):
        self.assertEqual(
            interpret_command("  Jarvis read  "), "read"
        )

    def test_invalid_command(self):
        self.assertEqual(
            interpret_command("unknown command"), "invalid"
        )

    def test_empty_command(self):
        self.assertEqual(interpret_command(""), "invalid")


if __name__ == "__main__":
    unittest.main()
