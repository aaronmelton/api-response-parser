"""Test class Config."""

# !/usr/bin/env python
# -*- coding: utf-8 -*-
#
# pylint: disable=invalid-name, duplicate-code

from re import match as re_match

from api_response_parser.config import Config


def test_config():
    """Test config.py"""
    # Application Variables
    config = Config()
    assert config.app_dict["author"] == "Aaron Melton <aaron@aaronmelton.com>"
    assert re_match("\\d{4}(-\\d{2}){2}", "2025-04-23")
    assert config.app_dict["desc"] == "A Python script to parse API results into a user-specified JSON string."
    assert config.app_dict["title"] == "api_response_parser"
    assert config.app_dict["url"] == "https://github.com/aaronmelton/api-response-parser"
    assert re_match("\\d{1,2}(\\.\\d{1,2}){2}", config.app_dict["version"])
