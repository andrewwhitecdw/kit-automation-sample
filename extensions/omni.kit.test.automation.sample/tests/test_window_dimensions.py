# SPDX-FileCopyrightText: Copyright (c) 2024 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: LicenseRef-NvidiaProprietary
#
# NVIDIA CORPORATION, its affiliates and licensors retain all intellectual
# property and proprietary rights in and to this material, related
# documentation and any modifications thereto. Any use, reproduction,
# disclosure or distribution of this material and related documentation
# without an express license agreement from NVIDIA CORPORATION or
# its affiliates is strictly prohibited.

import unittest
from unittest.mock import patch

import omni.ui as ui
from fastapi import HTTPException

from omni.kit.test.automation.sample.endpoints.window import window_dimensions


class TestWindowDimensions(unittest.IsolatedAsyncioTestCase):

    @patch.object(ui.Workspace, "get_windows", return_value=[])
    async def test_missing_window_returns_not_found_detail(self, _mock_get_windows):
        with self.assertRaises(HTTPException) as ctx:
            await window_dimensions("MissingWindow")

        self.assertEqual(ctx.exception.status_code, 404)
        self.assertIn("Failed to find visible window", ctx.exception.detail)
        self.assertNotIn("Error occured while fetching dimensions", ctx.exception.detail)


if __name__ == "__main__":
    unittest.main()
