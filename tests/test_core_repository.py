from custom_components.frisquet_connect_premium.repositories.core_repository import (
    _obfuscate_token_in_url,
)


def test_obfuscate_token_in_url():
    url = "https://example.com/api?site=123&token=secret-token&mode=auto"

    assert _obfuscate_token_in_url(url) == (
        "https://example.com/api?site=123&token=REDACTED&mode=auto"
    )


def test_obfuscate_token_in_url_without_token():
    url = "https://example.com/api?site=123&mode=auto"

    assert _obfuscate_token_in_url(url) == url
