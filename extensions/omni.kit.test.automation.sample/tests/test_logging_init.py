# SPDX-FileCopyrightText: Copyright (c) 2024 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: LicenseRef-NvidiaProprietary

import logging
import os
import shutil
import tempfile
import unittest
from unittest import mock

from omni.kit.test.automation.sample.utils import logging as sample_logging


class TestLoggingInit(unittest.TestCase):
    def setUp(self):
        self._logger = logging.getLogger("omni.kit.test.automation.sample")
        self._logger.handlers.clear()
        self._logger.setLevel(logging.NOTSET)

        self._tmp_dir = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self._tmp_dir)
        self.addCleanup(self._close_handlers)

    def _close_handlers(self):
        for handler in list(self._logger.handlers):
            handler.close()
        self._logger.handlers.clear()

    def test_logging_init_applies_configured_level(self):
        log_path = os.path.join(self._tmp_dir, "test.log")
        with mock.patch.object(sample_logging, "get_log_path", return_value=log_path):
            sample_logging.logging_init(logging.DEBUG)

        self.assertEqual(self._logger.level, logging.DEBUG)
        self.assertEqual(len(self._logger.handlers), 2)
        self.assertEqual(
            {handler.name for handler in self._logger.handlers},
            {"file_handler", "console_handler"},
        )
        for handler in self._logger.handlers:
            self.assertEqual(handler.level, logging.DEBUG)
