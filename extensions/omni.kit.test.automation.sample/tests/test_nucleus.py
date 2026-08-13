import pytest
from fastapi import HTTPException
from unittest.mock import AsyncMock, patch

from omni.kit.test.automation.sample.endpoints.nucleus import create_folder


@pytest.mark.asyncio
async def test_create_folder_ok():
    mock_result = AsyncMock()
    mock_result.name = "OK"
    with patch("omni.client.create_folder_async", return_value=mock_result):
        response = await create_folder("/test/path")
        assert response.status_code == 200
        assert "Folder created at path" in response.body.decode("utf-8")


@pytest.mark.asyncio
async def test_create_folder_already_exists():
    mock_result = AsyncMock()
    mock_result.name = "ERROR_ALREADY_EXISTS"
    with patch("omni.client.create_folder_async", return_value=mock_result):
        response = await create_folder("/test/path")
        assert response.status_code == 200
        assert "Folder already exists" in response.body.decode("utf-8")


@pytest.mark.asyncio
async def test_create_folder_other_error():
    mock_result = AsyncMock()
    mock_result.name = "ERROR_ACCESS_DENIED"
    with patch("omni.client.create_folder_async", return_value=mock_result):
        with pytest.raises(HTTPException) as exc_info:
            await create_folder("/test/path")
        assert exc_info.value.status_code == 500
        assert "Folder creation failed" in exc_info.value.detail


@pytest.mark.asyncio
async def test_create_folder_exception():
    with patch("omni.client.create_folder_async", side_effect=RuntimeError("connection failed")):
        with pytest.raises(HTTPException) as exc_info:
            await create_folder("/test/path")
        assert exc_info.value.status_code == 500
        assert "Folder creation failed" in exc_info.value.detail
