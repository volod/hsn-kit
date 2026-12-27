from unittest.mock import patch

from hsn_kit.metadata import (
    DISTRIBUTION_NAME,
    FALLBACK_VERSION,
    PACKAGE_NAME,
    project_info,
)


def test_project_info_reports_distribution_package_and_installed_version() -> None:
    with patch("hsn_kit.metadata.version", return_value="1.2.3"):
        info = project_info()

    assert info.distribution == DISTRIBUTION_NAME == "hsn-kit"
    assert info.package == PACKAGE_NAME == "hsn_kit"
    assert info.version == "1.2.3"


def test_project_info_has_a_source_checkout_fallback() -> None:
    from importlib.metadata import PackageNotFoundError

    with patch("hsn_kit.metadata.version", side_effect=PackageNotFoundError):
        info = project_info()

    assert info.package == "hsn_kit"
    assert info.version == FALLBACK_VERSION
