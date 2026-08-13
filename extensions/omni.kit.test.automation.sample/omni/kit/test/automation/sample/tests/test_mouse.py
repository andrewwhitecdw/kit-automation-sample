import pytest
from fastapi import HTTPException, status

from omni.kit.test.automation.sample.api_models.mouse_models import DragDropRequestModel
from omni.kit.test.automation.sample.endpoints.mouse import drag_and_drop
from omni.kit.test.automation.sample.utils import element_cache


@pytest.mark.asyncio
async def test_drag_and_drop_non_key_error_returns_500(monkeypatch):
    def raise_runtime_error(_):
        raise RuntimeError("unexpected cache failure")

    monkeypatch.setattr(element_cache, "get_cached_element", raise_runtime_error)

    request = DragDropRequestModel(element_id="missing_id", xpos=10.0, ypos=20.0)
    with pytest.raises(HTTPException) as exc_info:
        await drag_and_drop(request)
