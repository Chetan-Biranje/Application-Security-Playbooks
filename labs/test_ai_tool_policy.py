"""Offline LLM tool authorization boundary; no model calls."""
import unittest


def tool_allowed(tool, approved_tools, user_approved, trusted_origin):
    return (isinstance(tool, str) and tool in approved_tools
            and user_approved is True and trusted_origin is True)

class AIToolTests(unittest.TestCase):
    def test_explicit_approval(self):
        self.assertTrue(tool_allowed("read_public_docs", {"read_public_docs"}, True, True))
    def test_untrusted_instruction(self):
        self.assertFalse(tool_allowed("read_public_docs", {"read_public_docs"}, True, False))
    def test_write_not_allowlisted(self):
        self.assertFalse(tool_allowed("send_message", {"read_public_docs"}, True, True))
    def test_no_user_approval(self):
        self.assertFalse(tool_allowed("read_public_docs", {"read_public_docs"}, False, True))
