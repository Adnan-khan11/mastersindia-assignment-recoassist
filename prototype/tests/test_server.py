import json
import os
import unittest
from unittest.mock import patch
import server
from server import prepare_evidence

class EvidenceTests(unittest.TestCase):
    def setUp(self):
        self.record = {
            'id': 'EX-2091', 'type': 'Taxable value mismatch', 'period': 'Oct 2026',
            'prInvoice': 'NSL/26/884', 'gstrInvoice': 'NSL/26/884',
            'prDate': '08 Oct 2026', 'gstrDate': '08 Oct 2026',
            'prTaxable': 50000, 'gstrTaxable': 48000,
            'prTax': 9000, 'gstrTax': 8640,
            'prGstin': '27AABCN5678L1Z5', 'gstrGstin': '27AABCN5678L1Z5',
        }

    def test_calculates_amount_differences(self):
        evidence = prepare_evidence(self.record)
        fields = {item['field']: item for item in evidence['fieldDifferences']}
        self.assertEqual(fields['Taxable value']['purchaseRegister'], 50000)
        self.assertEqual(fields['Taxable value']['gstr2b'], 48000)
        self.assertEqual(fields['Taxable value']['absoluteDifference'], 2000)
        self.assertEqual(fields['Taxable value']['direction'], 'Purchase Register higher')
        self.assertEqual(fields['Tax amount']['purchaseRegister'], 9000)
        self.assertEqual(fields['Tax amount']['gstr2b'], 8640)

    def test_raw_gstin_is_not_sent_in_evidence(self):
        record = dict(self.record, prGstin='27AAAA1111A1Z1', gstrGstin='27BBBB2222B1Z2')
        evidence = prepare_evidence(record)
        serialised = str(evidence)
        self.assertNotIn('27AAAA1111A1Z1', serialised)
        self.assertNotIn('27BBBB2222B1Z2', serialised)
        self.assertEqual(evidence['supplierGstinComparison'], 'different')

    def test_missing_gstr_record_is_marked(self):
        record = dict(self.record, gstrInvoice='Not present', gstrDate='Not present', gstrTaxable=None, gstrTax=None)
        evidence = prepare_evidence(record)
        fields = {item['field']: item for item in evidence['fieldDifferences']}
        self.assertEqual(fields['Invoice number']['gstr2b'], 'Not present')
        self.assertIsNone(fields['Taxable value']['gstr2b'])
        self.assertEqual(evidence['supplierGstinComparison'], 'not_comparable')
        self.assertEqual(evidence['sourceRecordPresence'], {'purchaseRegister': 'present', 'gstr2b': 'missing'})
        self.assertNotIn('Supplier GSTIN', fields)

    def test_missing_gstin_value_is_not_reported_as_mismatch(self):
        record = dict(self.record, gstrGstin='Not present')
        evidence = prepare_evidence(record)
        self.assertEqual(evidence['supplierGstinComparison'], 'not_comparable')
        self.assertNotIn('Supplier GSTIN', {item['field'] for item in evidence['fieldDifferences']})

    def test_actual_gstin_difference_is_still_flagged_when_both_values_exist(self):
        record = dict(self.record, gstrGstin='07AABCN5678L1Z4')
        evidence = prepare_evidence(record)
        self.assertEqual(evidence['supplierGstinComparison'], 'different')
        self.assertIn('Supplier GSTIN', {item['field'] for item in evidence['fieldDifferences']})


    def test_live_gemini_response_is_parsed_and_certainty_is_controlled(self):
        result_payload = {
            "summary": "The taxable value differs by ₹2,000 and tax amount by ₹360.",
            "rootCauseHypotheses": ["An amendment or source-data difference may be involved; this is unconfirmed."],
            "recommendedSteps": ["Compare the original invoice and linked amendments."],
            "certaintyRationale": "The difference is confirmed from the supplied fields; its cause is not.",
            "vendorEmailSubject": "Clarification for invoice NSL/26/884",
            "vendorEmailBody": "Please verify the reported values and share any related amendment.",
        }
        api_response = {
            "model": "gemini-3.5-flash-lite",
            "usage": {"total_tokens": 123},
            "steps": [{"type": "model_output", "content": [{"type": "text", "text": json.dumps(result_payload, ensure_ascii=False)}]}],
        }
        class FakeResponse:
            def __enter__(self): return self
            def __exit__(self, *args): return False
            def read(self): return json.dumps(api_response, ensure_ascii=False).encode('utf-8')
        captured_requests = []
        def fake_urlopen(request, timeout):
            captured_requests.append(request)
            return FakeResponse()
        with patch.dict(os.environ, {"GEMINI_API_KEY": "unit-test-key"}), patch.object(server.urllib.request, "urlopen", side_effect=fake_urlopen):
            evidence = prepare_evidence(self.record)
            result = server.call_gemini(evidence)
        sent_body = json.loads(captured_requests[0].data.decode("utf-8"))
        self.assertFalse(sent_body["store"])
        self.assertEqual(sent_body["generation_config"]["temperature"], 0.2)
        self.assertNotIn("27AABCN5678L1Z5", sent_body["input"])
        self.assertIn('"absoluteDifference": 2000', sent_body["input"])
        self.assertEqual(captured_requests[0].headers.get("X-goog-api-key"), "unit-test-key")
        self.assertEqual(result["source"], "live_gemini")
        self.assertEqual(result["detectionCertainty"], "High")
        self.assertEqual(result["causeCertainty"], "Unconfirmed")
        self.assertEqual(result["usage"]["total_tokens"], 123)
        self.assertEqual(result["model"], "gemini-3.5-flash-lite")


    def test_provider_error_includes_safe_diagnostics_without_key(self):
        provider_payload = {
            "error": {
                "code": 403,
                "status": "PERMISSION_DENIED",
                "message": "Project is unavailable for this API.",
                "details": [{
                    "reason": "FREE_TIER_VERIFICATION_REQUIRED",
                    "metadata": {"service": "generativelanguage.googleapis.com"}
                }]
            }
        }
        class FakeHTTPError(server.urllib.error.HTTPError):
            def __init__(self):
                super().__init__(url=server.API_URL, code=403, msg="Forbidden", hdrs=None, fp=None)
            def read(self):
                return json.dumps(provider_payload).encode("utf-8")
        with patch.dict(os.environ, {"GEMINI_API_KEY": "unit-test-secret-key"}), patch.object(server.urllib.request, "urlopen", side_effect=FakeHTTPError()):
            evidence = prepare_evidence(self.record)
            with self.assertRaises(RuntimeError) as raised:
                server.call_gemini(evidence)
        message = str(raised.exception)
        self.assertIn("HTTP 403 PERMISSION_DENIED", message)
        self.assertIn("FREE_TIER_VERIFICATION_REQUIRED", message)
        self.assertIn("generativelanguage.googleapis.com", message)
        self.assertNotIn("unit-test-secret-key", message)

    def test_retries_transient_503_twice_then_returns_live_result(self):
        fake_result = {"source": "live_gemini", "model": "gemini-3.5-flash-lite"}
        calls = {"count": 0}
        def fake_once(evidence):
            calls["count"] += 1
            if calls["count"] < 3:
                raise server.GeminiAPIError("Google Gemini returned HTTP 503 UNAVAILABLE", 503)
            return dict(fake_result)
        with patch.object(server, "_call_gemini_once", side_effect=fake_once), patch.object(server.time, "sleep") as sleep_mock:
            result = server.call_gemini({"fieldDifferences": [{"field": "Taxable value"}]})
        self.assertEqual(calls["count"], 3)
        self.assertEqual(sleep_mock.call_count, 2)
        self.assertEqual(result["retryCount"], 2)
        self.assertIn("totalLatencyMs", result)

    def test_non_503_gemini_error_is_not_retried(self):
        def fake_once(evidence):
            raise server.GeminiAPIError("Google Gemini returned HTTP 403 PERMISSION_DENIED", 403)
        with patch.object(server, "_call_gemini_once", side_effect=fake_once), patch.object(server.time, "sleep") as sleep_mock:
            with self.assertRaises(server.GeminiAPIError) as raised:
                server.call_gemini({"fieldDifferences": [{"field": "Taxable value"}]})
        self.assertEqual(raised.exception.status_code, 403)
        self.assertEqual(sleep_mock.call_count, 0)


    def test_basic_auth_accepts_correct_password(self):
        import base64
        class FakeHeaders(dict):
            pass
        class FakeHandler:
            headers = FakeHeaders({"Authorization": "Basic " + base64.b64encode(b"reviewer:demo-secret").decode()})
        with patch.object(server, "ACCESS_PASSWORD", "demo-secret"):
            self.assertTrue(server.RecoAssistHandler.is_authorized(FakeHandler()))

    def test_basic_auth_rejects_incorrect_password(self):
        import base64
        class FakeHeaders(dict):
            pass
        class FakeHandler:
            headers = FakeHeaders({"Authorization": "Basic " + base64.b64encode(b"reviewer:wrong-secret").decode()})
        with patch.object(server, "ACCESS_PASSWORD", "demo-secret"):
            self.assertFalse(server.RecoAssistHandler.is_authorized(FakeHandler()))

    def test_basic_auth_rejects_missing_header(self):
        class FakeHeaders(dict):
            pass
        class FakeHandler:
            headers = FakeHeaders()
        with patch.object(server, "ACCESS_PASSWORD", "demo-secret"):
            self.assertFalse(server.RecoAssistHandler.is_authorized(FakeHandler()))


    def test_hosted_runtime_requires_gemini_key_and_access_password(self):
        with patch.dict(os.environ, {"RECOASSIST_REQUIRE_PRODUCTION_SECRETS": "true"}, clear=False), patch.object(server, "ACCESS_PASSWORD", ""):
            os.environ.pop("GEMINI_API_KEY", None)
            with self.assertRaises(RuntimeError) as raised:
                server.validate_runtime_config()
        self.assertIn("GEMINI_API_KEY", str(raised.exception))
        self.assertIn("RECOASSIST_ACCESS_PASSWORD", str(raised.exception))

    def test_local_runtime_does_not_require_hosted_secrets(self):
        with patch.dict(os.environ, {"RECOASSIST_REQUIRE_PRODUCTION_SECRETS": "false"}, clear=False):
            server.validate_runtime_config()

    def test_rejects_non_numeric_amount(self):
        record = dict(self.record, prTaxable='fifty thousand')
        with self.assertRaises(ValueError):
            prepare_evidence(record)

if __name__ == '__main__':
    unittest.main()
