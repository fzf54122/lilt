# -*- coding: utf-8 -*-
# @Time    : 2025/12/22 下午7:05
# @Author  : fzf
# @FileName: test_all.py
# @Software: PyCharm
import unittest

from rich_utils.config import RichConfig
from rich_utils.enums import ModuleEnums
from rich_utils.core import (LoggerHandler, ProgressHandler, TableHandler,
                             SyntaxHighlightingHandler, LayoutHandler, SpinnerHandler,
                             ColorGradientsHandler, DashboardHandler, StatsHandler,
                             TimerHandler, RotateLogHandler)
from rich_utils.utils import (ColorHandler,
                              FileHandler,
                              FormattingHandler,
                              MathHandler)


class TestModuleEnums(unittest.TestCase):

    def setUp(self):
        self.config = RichConfig()

    def test_get_handler_log(self):
        handler = ModuleEnums.get_handler(ModuleEnums.LOG, self.config)
        self.assertIsInstance(handler, LoggerHandler)

    def test_get_handler_progress(self):
        handler = ModuleEnums.get_handler(ModuleEnums.PROGRESS, self.config)
        self.assertIsInstance(handler, ProgressHandler)

    def test_get_handler_table(self):
        handler = ModuleEnums.get_handler(ModuleEnums.TABLE, self.config)
        self.assertIsInstance(handler, TableHandler)

    def test_get_handler_syntax_highlighting(self):
        handler = ModuleEnums.get_handler(ModuleEnums.SYNTAX_HIGHLIGHTING, self.config)
        self.assertIsInstance(handler, SyntaxHighlightingHandler)

    def test_get_handler_layout(self):
        handler = ModuleEnums.get_handler(ModuleEnums.LAYOUT, self.config)
        self.assertIsInstance(handler, LayoutHandler)

    def test_get_handler_spinner(self):
        handler = ModuleEnums.get_handler(ModuleEnums.SPINNER, self.config)
        self.assertIsInstance(handler, SpinnerHandler)

    def test_get_handler_color_gradients(self):
        handler = ModuleEnums.get_handler(ModuleEnums.COLOR_GRADIENTS, self.config)
        self.assertIsInstance(handler, ColorGradientsHandler)

    def test_get_handler_dashboard(self):
        handler = ModuleEnums.get_handler(ModuleEnums.DASHBOARD, self.config)
        self.assertIsInstance(handler, DashboardHandler)

    def test_get_handler_stats(self):
        handler = ModuleEnums.get_handler(ModuleEnums.STATS, self.config)
        self.assertIsInstance(handler, StatsHandler)

    def test_get_handler_timer(self):
        handler = ModuleEnums.get_handler(ModuleEnums.TIMER, self.config)
        self.assertIsInstance(handler, TimerHandler)

    def test_get_handler_rotate_log(self):
        handler = ModuleEnums.get_handler(ModuleEnums.ROTATE_LOG, self.config)
        self.assertIsInstance(handler, RotateLogHandler)

    def test_get_handler_invalid(self):
        handler = ModuleEnums.get_handler("invalid_action", self.config)
        self.assertIsNone(handler)

    def test_get_handler_color(self):
        handler = ModuleEnums.get_handler(ModuleEnums.COLOR, self.config)
        self.assertIsInstance(handler, ColorHandler)

    def test_get_handler_file(self):
        handler = ModuleEnums.get_handler(ModuleEnums.FILE, self.config)
        self.assertIsInstance(handler, FileHandler)

    def test_get_handler_formatting(self):
        handler = ModuleEnums.get_handler(ModuleEnums.FORMATTING, self.config)
        self.assertIsInstance(handler, FormattingHandler)

    def test_get_handler_math(self):
        handler = ModuleEnums.get_handler(ModuleEnums.MATH, self.config)
        self.assertIsInstance(handler, MathHandler)
