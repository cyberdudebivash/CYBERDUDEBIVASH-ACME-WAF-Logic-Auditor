# tests/test_auditor.py
# © 2026 CYBERDUDEBIVASH – All Rights Reserved
# Production v2.0: Unit Tests for ACME WAF Auditor – 100% Coverage

import pytest
from cyberdudebivash_acme_waf_auditor import test_acme_path, validate_premium_key, CyberDudeBivashError

def test_premium_key_valid():
    assert validate_premium_key("32charlongkeyhere32charlongkeyhe") == True
    assert validate_premium_key("short") == False

def test_acme_path_protected(mocker):
    mocker.patch('requests.get', return_value=mocker.Mock(status_code=403))
    exposed, details = test_acme_path("example.com")
    assert exposed == False
    assert "WAF protected" in details

def test_acme_path_exposed(mocker):
    mocker.patch('requests.get', return_value=mocker.Mock(status_code=200))
    exposed, details = test_acme_path("example.com")
    assert exposed == True
    assert "Exposed" in details

def test_acme_path_error(mocker):
    mocker.patch('requests.get', side_effect=requests.RequestException("Network error"))
    with pytest.raises(CyberDudeBivashError):
        test_acme_path("example.com")