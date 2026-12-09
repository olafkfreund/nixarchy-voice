"""Omarchy's Super+D runs `omarchy-voice toggle` (nixarchy#2201).

Run with: python3 -m unittest discover -s tests
"""

import unittest
from unittest import mock

import _isolated  # noqa: F401  -- before any omarchy_voice import (#99)

from omarchy_voice import cli


class TestQuattroVerbs(unittest.TestCase):
    def test_bare_verbs_reach_the_daemon_like_listen(self):
        for verb in ("toggle", "start"):
            with mock.patch.object(cli, "send_control", return_value="ok") as send:
                self.assertEqual(cli.main([verb]), 0)
            send.assert_called_once_with(verb)


if __name__ == "__main__":
    unittest.main()
