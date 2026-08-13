# SPDX-FileCopyrightText: Copyright (c) 2024 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: LicenseRef-NvidiaProprietary

import logging
import unittest
from unittest.mock import MagicMock, patch

from omni.kit.test.automation.sample.utils.usd_helper import UsdHelper


class TestUsdHelper(unittest.TestCase):
    def test_getXform_from_current_stage_does_not_escape_prim_path(self):
        """Paths containing &, <, > must be passed to GetPrimAtPath unchanged."""
        stage = MagicMock()
        prim = MagicMock()
        stage.GetPrimAtPath.return_value = prim

        expected_xform = ((1.0, 2.0, 3.0), (0.0, 0.0, 0.0), (1.0, 1.0, 1.0), (0.0, 0.0, 0.0), 0)

        with patch.object(UsdHelper, "get_stage", return_value=stage):
            with patch(
                "omni.kit.test.automation.sample.utils.usd_helper.UsdGeom",
            ) as mock_usdgeom:
                mock_api = MagicMock()
                mock_api.GetXformVectors.return_value = expected_xform
                mock_usdgeom.XformCommonAPI.return_value = mock_api

                result = UsdHelper.getXform_from_current_stage("/World/prim&A<B>C", time=42)

        stage.GetPrimAtPath.assert_called_once_with("/World/prim&A<B>C")
        mock_api.GetXformVectors.assert_called_once_with(42)
        self.assertEqual(result, expected_xform)


