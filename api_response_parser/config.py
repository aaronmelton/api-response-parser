"""api_response_parser Config Class."""

# !/usr/bin/env python
# -*- coding: utf-8 -*-
#


from dataclasses import dataclass
from datetime import datetime
from os import environ as os_environ


@dataclass
class Config:
    """Class for Application variables."""

    def __init__(self):
        """Application Variables."""
        self.app_dict = {
            "author": "Aaron Melton <aaron@aaronmelton.com>",
            "date": "2025-04-23",
            "desc": "A Python script to parse API results into a user-specified JSON string.",
            "title": "api_response_parser",
            "url": "https://github.com/aaronmelton/api-response-parser",
            "version": "0.1.0",
        }

        # Logging Variables
        self.log_dict = {
            "filename": f"""{os_environ.get("LOG_PATH", "./log/")}{self.app_dict["title"]}_{datetime.now().strftime("%Y%m%d")}.log""",
            "level": os_environ.get("LOG_LEVEL", "INFO"),
            "path": os_environ.get("LOG_PATH", "./log/"),
        }

        # API Keys
        self.key_dict = {
            "api_key": os_environ.get("API_KEY", None),
        }
