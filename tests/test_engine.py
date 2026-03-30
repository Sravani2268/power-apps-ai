import pytest
from unittest.mock import MagicMock, patch
from power_apps_agent.engine import PowerAppsAIEngine

@pytest.fixture
def mock_genai():
    with patch('google.generativeai.GenerativeModel') as mock_model:
        mock_instance = MagicMock()
        mock_model.return_value = mock_instance
        yield mock_instance

def test_generate_formula(mock_genai):
    # Setup mock
    mock_response = MagicMock()
    mock_response.text = "Filter(Gallery1, Status='Completed')"
    mock_genai.generate_content.return_value = mock_response

    # Initialize engine with fake key
    engine = PowerAppsAIEngine(api_key="fake-key")
    result = engine.generate_formula("Filter gallery by Completed status")

    assert "Filter(Gallery1, Status='Completed')" in result

def test_explain_formula(mock_genai):
    mock_response = MagicMock()
    mock_response.text = "This formula looks up the account name."
    mock_genai.generate_content.return_value = mock_response

    engine = PowerAppsAIEngine(api_key="fake-key")
    result = engine.explain_formula("Lookup(Accounts, ID=1).Name")

    assert "account name" in result.lower()

def test_troubleshoot_error(mock_genai):
    mock_response = MagicMock()
    mock_response.text = "Check the data source connection."
    mock_genai.generate_content.return_value = mock_response

    engine = PowerAppsAIEngine(api_key="fake-key")
    result = engine.troubleshoot_error("Resource not found")

    assert "connection" in result.lower()
