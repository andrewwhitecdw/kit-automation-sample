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

from omni.kit.test.automation.sample.utils.omnielement import OmniElement, logger


class FakeWidget:
    pass


class FakeWidgetRef:
    widget = FakeWidget()
    path = "/test/path"


class TestOmniElementSelectedFallback(unittest.TestCase):
    def test_selected_fallback_error_message(self):
        """When widget.selected and as_bool are both missing, the error must mention 'selected'."""
        element = OmniElement(FakeWidgetRef())
        with patch.object(logger, "warning") as mock_warning:
            result = element.selected
        self.assertIsInstance(result, str)
        self.assertIn("'selected'", result)
        self.assertNotIn("'text'", result)
        mock_warning.assert_called_once()
