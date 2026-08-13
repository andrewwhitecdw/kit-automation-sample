# SPDX-FileCopyrightText: Copyright (c) 2024 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: LicenseRef-NvidiaProprietary
#
# NVIDIA CORPORATION, its affiliates and licensors retain all intellectual
# property and proprietary rights in and to this material, related
# documentation and any modifications thereto. Any use, reproduction,
# disclosure or distribution of this material and related documentation
# without an express license agreement from NVIDIA CORPORATION or
# its affiliates is strictly prohibited.

import pytest
from unittest.mock import MagicMock, patch

from fastapi import HTTPException

from omni.kit.test.automation.sample.endpoints.viewport import viewport_resolution


@pytest.mark.asyncio
async def test_viewport_resolution_invalid_format_raises_detail():
    """Invalid custom resolution must raise HTTPException with detail=, not message=."""
    mock_viewport = MagicMock()
    mock_viewport.id = "test_viewport"

    with patch(
        "omni.kit.test.automation.sample.endpoints.viewport.get_active_viewport",
        return_value=mock_viewport,
    ):
        with patch(
            "omni.kit.test.automation.sample.endpoints.viewport.carb.settings.get_settings",
            return_value=MagicMock(),
        ):
            with pytest.raises(HTTPException) as exc_info:
                await viewport_resolution("abcXdef")

