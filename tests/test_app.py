"""Unit tests for the OpenShift Dev Spaces onboarding demo service."""

from http.server import ThreadingHTTPServer
import json
import threading
import unittest
import urllib.request

from app import OnboardingHandler


class TestOnboardingApp(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), OnboardingHandler)
        cls.port = cls.server.server_address[1]
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls) -> None:
        cls.server.shutdown()
        cls.server.server_close()

    def test_dashboard_html(self) -> None:
        with urllib.request.urlopen(f"http://127.0.0.1:{self.port}/", timeout=5) as resp:
            self.assertEqual(resp.status, 200)
            body = resp.read().decode("utf-8")
            self.assertIn("OpenShift Dev Spaces", body)
            self.assertIn("5-Minute Onboarding Flow", body)

    def test_health_endpoint(self) -> None:
        with urllib.request.urlopen(f"http://127.0.0.1:{self.port}/api/health", timeout=5) as resp:
            self.assertEqual(resp.status, 200)
            data = json.loads(resp.read().decode("utf-8"))
            self.assertEqual(data["status"], "ok")
            self.assertEqual(data["service"], "devspaces-onboarding-demo")

    def test_info_endpoint(self) -> None:
        with urllib.request.urlopen(f"http://127.0.0.1:{self.port}/api/info", timeout=5) as resp:
            self.assertEqual(resp.status, 200)
            data = json.loads(resp.read().decode("utf-8"))
            self.assertIn("architecture", data)
            self.assertIn("python_version", data)
            self.assertIn("timestamp_utc", data)


if __name__ == "__main__":
    unittest.main()
