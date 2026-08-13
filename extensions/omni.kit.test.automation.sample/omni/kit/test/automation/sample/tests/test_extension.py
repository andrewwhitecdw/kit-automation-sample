import asyncio
from unittest.mock import MagicMock, patch

from omni.kit.test.automation.sample.endpoints.extension import extension_list


def test_extension_list_uses_documented_keys():
    manager = MagicMock()
    manager.get_extensions.return_value = [{"id": "ext.a-1.0.0"}]
    manager.sync_registry.return_value = None
    manager.get_registry_extensions.return_value = [{"id": "ext.b-1.0.0"}]

    app = MagicMock()
    app.get_extension_manager.return_value = manager

    with patch("omni.kit.app.get_app", return_value=app):
        result = asyncio.run(extension_list())

    assert result["product_extensions"] == manager.get_extensions.return_value
    assert result["registry_extensions"] == manager.get_registry_extensions.return_value
    assert result["product_extensions_count"] == 1
    assert result["registry_extensions_count"] == 1
    assert "extensions" not in result
    assert "product_extension_count" not in result
