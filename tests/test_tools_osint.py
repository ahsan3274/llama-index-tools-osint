from unittest.mock import MagicMock, patch

import pytest
from llama_index.core.tools.tool_spec.base import BaseToolSpec
from llama_index.tools.osint import OSINTToolSpec


class TestOSINTToolSpec:
    """Tests for OSINTToolSpec."""

    def test_class_inheritance(self) -> None:
        """Verify OSINTToolSpec extends BaseToolSpec."""
        names = [b.__name__ for b in OSINTToolSpec.__mro__]
        assert BaseToolSpec.__name__ in names

    def test_spec_functions(self) -> None:
        """Verify all expected tool methods are declared."""
        assert OSINTToolSpec.spec_functions == [
            "get_enriched_reports",
            "get_categories",
            "domain_recon",
            "social_lookup",
        ]

    @patch("llama_index.tools.osint.base.requests.get")
    def test_get_enriched_reports_all(self, mock_get: MagicMock) -> None:
        """Test fetching all category reports."""
        mock_response = MagicMock()
        mock_response.json.return_value = {
            "status": "success",
            "date": "2026-04-10",
            "reports": [
                {
                    "category": "cybersecurity",
                    "enriched": True,
                    "article_count": 42,
                    "confidence": 0.85,
                    "briefing": "Multiple zero-day exploits detected...",
                    "generated_at": "2026-04-10T02:30:00Z",
                    "articles": [],
                }
            ],
            "total_categories": 15,
        }
        mock_response.status_code = 200
        mock_get.return_value = mock_response

        tool = OSINTToolSpec(api_key="osint_test_key")
        result = tool.get_enriched_reports()

        assert "cybersecurity" in result
        call_url = mock_get.call_args[0][0]
        assert "/api/v1/reports/enriched" in call_url
        call_params = mock_get.call_args[1]["params"]
        assert call_params["api_key"] == "osint_test_key"

    @patch("llama_index.tools.osint.base.requests.get")
    def test_get_enriched_reports_by_category(
        self, mock_get: MagicMock
    ) -> None:
        """Test fetching a single category report."""
        mock_response = MagicMock()
        mock_response.json.return_value = {
            "status": "success",
            "date": "2026-04-10",
            "reports": [
                {
                    "category": "finance",
                    "enriched": True,
                    "article_count": 28,
                    "confidence": 0.78,
                    "briefing": "Market volatility continues...",
                    "generated_at": "2026-04-10T02:30:00Z",
                    "articles": [],
                }
            ],
            "total_categories": 1,
        }
        mock_response.status_code = 200
        mock_get.return_value = mock_response

        tool = OSINTToolSpec(api_key="osint_test_key")
        result = tool.get_enriched_reports(category="finance")

        assert "finance" in result
        call_url = mock_get.call_args[0][0]
        assert "/api/v1/reports/enriched" in call_url
        call_params = mock_get.call_args[1]["params"]
        assert call_params["category"] == "finance"

    @patch("llama_index.tools.osint.base.requests.get")
    def test_get_categories(self, mock_get: MagicMock) -> None:
        """Test listing categories."""
        mock_response = MagicMock()
        mock_response.json.return_value = {
            "status": "success",
            "categories": [
                {
                    "name": "cybersecurity",
                    "confidence": 0.85,
                    "article_count": 42,
                    "enriched": True,
                },
                {
                    "name": "geopolitics",
                    "confidence": 0.91,
                    "article_count": 56,
                    "enriched": True,
                },
            ],
        }
        mock_response.status_code = 200
        mock_get.return_value = mock_response

        tool = OSINTToolSpec(api_key="osint_test_key")
        result = tool.get_categories()

        assert "cybersecurity" in result
        assert "geopolitics" in result

    @patch("llama_index.tools.osint.base.requests.get")
    def test_domain_recon(self, mock_get: MagicMock) -> None:
        """Test domain reconnaissance."""
        mock_response = MagicMock()
        mock_response.json.return_value = {
            "status": "success",
            "domain": "example.com",
            "dns": {
                "A": ["93.184.216.34"],
                "MX": ["0 ."],
                "NS": ["a.iana-servers.net", "b.iana-servers.net"],
            },
            "whois": {
                "domain_name": "EXAMPLE.COM",
                "registrar": "RESERVED-Internet Assigned Numbers Authority",
            },
            "ip_info": {
                "country": "United States",
                "org": "Edgecast Inc.",
            },
        }
        mock_response.status_code = 200
        mock_get.return_value = mock_response

        tool = OSINTToolSpec(api_key="osint_test_key")
        result = tool.domain_recon("example.com")

        assert "example.com" in result
        assert "93.184.216.34" in result
        call_url = mock_get.call_args[0][0]
        assert "/api/v1/recon/example.com" in call_url

    @patch("llama_index.tools.osint.base.requests.get")
    def test_social_lookup(self, mock_get: MagicMock) -> None:
        """Test social media lookup."""
        mock_response = MagicMock()
        mock_response.json.return_value = {
            "status": "success",
            "username": "zuck",
            "profiles": [
                {
                    "platform": "github",
                    "url": "https://github.com/zuck",
                    "status": 200,
                },
                {
                    "platform": "twitter",
                    "url": "https://twitter.com/zuck",
                    "status": 200,
                },
            ],
        }
        mock_response.status_code = 200
        mock_get.return_value = mock_response

        tool = OSINTToolSpec(api_key="osint_test_key")
        result = tool.social_lookup("zuck")

        assert "zuck" in result
        assert "github" in result
        call_url = mock_get.call_args[0][0]
        assert "/api/v1/social/zuck" in call_url

    @patch("llama_index.tools.osint.base.requests.get")
    def test_auth_error_401(self, mock_get: MagicMock) -> None:
        """Test handling of missing API key error."""
        mock_response = MagicMock()
        mock_response.status_code = 401
        mock_response.json.return_value = {"error": "API key required"}
        mock_get.return_value = mock_response

        tool = OSINTToolSpec(api_key="invalid")
        result = tool.get_categories()

        assert "error" in result.lower()
        assert "API key" in result

    @patch("llama_index.tools.osint.base.requests.get")
    def test_auth_error_403(self, mock_get: MagicMock) -> None:
        """Test handling of invalid API key error."""
        mock_response = MagicMock()
        mock_response.status_code = 403
        mock_get.return_value = mock_response

        tool = OSINTToolSpec(api_key="invalid")
        result = tool.get_categories()

        assert "Invalid API key" in result

    @patch("llama_index.tools.osint.base.requests.get")
    def test_rate_limit_429(self, mock_get: MagicMock) -> None:
        """Test handling of rate limit error."""
        mock_response = MagicMock()
        mock_response.status_code = 429
        mock_response.headers = {"content-type": "application/json"}
        mock_response.json.return_value = {
            "detail": {
                "message": "Daily limit reached (50 requests). Upgrade to Pro or Enterprise.",
                "tier": "Free",
            }
        }
        mock_get.return_value = mock_response

        tool = OSINTToolSpec(api_key="osint_free_key")
        result = tool.get_enriched_reports()

        assert "Daily limit" in result

    @patch("llama_index.tools.osint.base.requests.get")
    def test_no_reports_cached(self, mock_get: MagicMock) -> None:
        """Test handling of empty reports response."""
        mock_response = MagicMock()
        mock_response.json.return_value = {"status": "error", "message": "No reports cached yet."}
        mock_response.status_code = 200
        mock_get.return_value = mock_response

        tool = OSINTToolSpec(api_key="osint_test_key")
        result = tool.get_enriched_reports()

        assert "No reports" in result

    def test_to_tool_list(self) -> None:
        """Verify tools can be generated from spec."""
        tool = OSINTToolSpec(api_key="osint_test_key")
        tools = tool.to_tool_list()

        assert len(tools) == 4
        tool_names = [t.metadata.name for t in tools]
        assert "get_enriched_reports" in tool_names
        assert "get_categories" in tool_names
        assert "domain_recon" in tool_names
        assert "social_lookup" in tool_names
