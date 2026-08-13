import pytest
from fastapi import HTTPException
from unittest.mock import patch

from omni.kit.test.automation.sample.endpoints.window import close_window, LOG_WINDOW_NOT_FOUND, LOG_WINDOW_CLOSE_ERROR


@pytest.mark.asyncio
async def test_close_window_not_found_preserves_specific_404_detail():
    with patch(
        "omni.kit.test.automation.sample.endpoints.window.ui.Workspace.get_windows",
        return_value=[],
    ):
        with pytest.raises(HTTPException) as exc_info:
            await close_window("MissingWindow")

    assert exc_info.value.status_code == 404
    assert exc_info.value.detail == f"{LOG_WINDOW_NOT_FOUND}: MissingWindow"


class _BrokenWindow:
    title = "BrokenWindow"
    _visible = True

    @property
    def visible(self):
        return self._visible

    @visible.setter
    def visible(self, value):
        raise RuntimeError("simulated close failure")


@pytest.mark.asyncio
async def test_close_window_generic_exception_returns_close_error_detail():
    with patch(
        "omni.kit.test.automation.sample.endpoints.window.ui.Workspace.get_windows",
        return_value=[_BrokenWindow()],
    ):
        with pytest.raises(HTTPException) as exc_info:
            await close_window("BrokenWindow")

