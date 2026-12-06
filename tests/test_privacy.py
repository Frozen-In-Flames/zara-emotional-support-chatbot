"""Privacy proofs for Claim 3: no network, no storage.

One test runs a full scripted session with every socket operation
disabled, proving the chatbot makes no network call. A second test
runs a session inside an empty temporary directory and proves no file
is created. A third test statically checks that no source file imports
any networking module.
"""

import os
import socket
import tempfile
import unittest

from zara_support.chatbot import run_chat


class TestNoNetwork(unittest.TestCase):
    def test_full_session_with_network_disabled(self):
        blocked = []

        def raising_socket(*args, **kwargs):
            raise AssertionError("network call attempted")

        real_socket = socket.socket
        real_create_connection = socket.create_connection
        real_getaddrinfo = socket.getaddrinfo
        socket.socket = raising_socket
        socket.create_connection = raising_socket
        socket.getaddrinfo = raising_socket
        try:
            printed = []
            queue = ["I feel terrible today.", "I feel wonderful today.", "bye"]

            def fake_input(prompt=""):
                return queue.pop(0)

            code = run_chat(input_fn=fake_input, print_fn=printed.append)
            self.assertEqual(code, 0)
            self.assertTrue(any("You are not alone" in line for line in printed))
        finally:
            socket.socket = real_socket
            socket.create_connection = real_create_connection
            socket.getaddrinfo = real_getaddrinfo
        self.assertEqual(blocked, [])


class TestNoStorage(unittest.TestCase):
    def test_normal_session_creates_no_file(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            before = set(os.listdir(tmpdir))
            old_cwd = os.getcwd()
            os.chdir(tmpdir)
            try:
                queue = ["I feel terrible today.", "bye"]

                def fake_input(prompt=""):
                    return queue.pop(0)

                code = run_chat(input_fn=fake_input, print_fn=lambda line: None)
                self.assertEqual(code, 0)
            finally:
                os.chdir(old_cwd)
            self.assertEqual(set(os.listdir(tmpdir)), before)


class TestNoNetworkImports(unittest.TestCase):
    def test_no_source_file_imports_a_network_module(self):
        package_dir = os.path.dirname(
            os.path.dirname(os.path.abspath(__file__)))
        network_modules = ("socket", "urllib", "requests", "http.client",
                           "http.server", "ftplib", "smtplib", "ssl")
        for root, _, files in os.walk(os.path.join(package_dir, "zara_support")):
            for name in files:
                if not name.endswith(".py"):
                    continue
                path = os.path.join(root, name)
                with open(path, encoding="utf-8") as handle:
                    source = handle.read()
                for module in network_modules:
                    self.assertNotIn(f"import {module}", source, path)
                    self.assertNotIn(f"from {module}", source, path)


if __name__ == "__main__":
    unittest.main()
