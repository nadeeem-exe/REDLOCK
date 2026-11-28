import unittest

from password_web import app


class GenerateEndpointTests(unittest.TestCase):
    def setUp(self) -> None:
        self.client = app.test_client()

    def test_malformed_json_returns_json_error(self) -> None:
        response = self.client.post(
            "/api/generate",
            data="{",
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.get_json(), {"error": "Request body must be valid JSON."})

    def test_non_json_content_type_returns_json_error(self) -> None:
        response = self.client.post(
            "/api/generate",
            data='{"length": 16}',
            content_type="text/plain",
        )

        self.assertEqual(response.status_code, 415)
        self.assertEqual(
            response.get_json(),
            {"error": "Content-Type must be application/json."},
        )

    def test_non_object_json_returns_json_error(self) -> None:
        response = self.client.post("/api/generate", json=["length", 16])

        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.get_json(), {"error": "Request body must be a JSON object."})


if __name__ == "__main__":
    unittest.main()
