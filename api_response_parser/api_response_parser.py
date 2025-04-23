"""api_response_parser."""

# !/usr/bin/env python
# -*- coding: utf-8 -*-
#

import sys
from time import perf_counter
from typing import Any, Callable, Dict, Optional

import requests
from aaron_common_libs.common_funcs import argument, cli, pretty_print, subcommand
from aaron_common_libs.logger.custom_logger import CustomLogger
from config import Config

config = Config()
logging_handler = CustomLogger(log_dict=config.log_dict)
logger = logging_handler.default
logger_all = logging_handler.all


def example_mapper(data: Dict[str, Any]) -> Dict[str, Any]:
    """Example mapper function to structure API data.

    Args:
        data: Raw API response data.

    Returns:
        A structured dictionary with selected fields.
    """
    return {
        "user_id": data.get("id"),
        "full_name": f"""{data.get("firstName", "")} {data.get("lastName", "")}""",
        "email": data.get("email"),
        "username": data.get("username"),
        "city": data.get("address", {}).get("city"),
        "company": data.get("company", {}).get("name"),
    }


def fetch_and_map_api_data(
    url: str,
    params: Optional[Dict[str, Any]] = None,
    headers: Optional[Dict[str, str]] = None,
    map_func: Optional[Callable[[Dict[str, Any]], Dict[str, Any]]] = None,
) -> Dict[str, Any]:
    """Fetches data from the API and maps the response using a user-defined function.

    Args:
        url: The API endpoint to fetch data from.
        params: Optional query parameters for the request.
        headers: Optional headers for the request.
        map_func: A callable to transform the API response JSON into a structured format.

    Returns:
        A dictionary representing the structured JSON output.

    Raises:
        ValueError: If the response does not contain valid JSON or mapping fails.
        requests.RequestException: If the request fails.
    """
    try:
        logger.info("Sending request to URL: %s", url)
        response = requests.get(url, params=params, headers=headers)
        response.raise_for_status()
        logger.debug("Response received: %s", pretty_print(response.text))

        data = response.json()
        logger.info("API response successfully parsed as JSON")

        if map_func is not None:
            mapped_data = map_func(data)
            logger.debug("Mapped data: %s", mapped_data)
            return mapped_data

        return data
    except requests.RequestException as req_err:
        logger.error("Request failed: %s", str(req_err))
        raise
    except ValueError as val_err:
        logger.error("JSON parsing or mapping failed: %s", str(val_err))
        raise


# Sub-Commands for make_api_call operations
@subcommand(
    [
        argument("--test1", help="This is a test!", action="store_true", required=False),
    ]
)
def make_api_call(args):
    """Subcommand options for make_api_call operations."""
    logger.debug("args==%s", vars(args))
    test_results = {}
    if args.test1:
        test_results = fetch_and_map_api_data(url="https://dummyjson.com/users/1", map_func=example_mapper)
    return test_results


def main():
    """Do Something."""
    start_time = perf_counter()

    logger.info("")
    logger_all.info("---------- START START START ----------")
    logger_all.info(
        "%s v%s (%s)",
        config.app_dict["title"],
        config.app_dict["version"],
        config.app_dict["date"],
    )

    required_vars = {}
    find_null_vars = [value for value in required_vars.items() if None is value[1]]
    if find_null_vars:
        logger.error("Missing Environment Variable(s): %s", find_null_vars)
        print(f"\nERROR: Missing Environment Variable(s): {find_null_vars}")
    else:
        args = cli.parse_args()
        if args.subcommand is None:
            cli.print_help()
        else:
            arg_results = args.func(args)
            if arg_results:
                print(pretty_print(arg_results))
            else:
                cli.print_help()

    logger_all.info("Total Execution Time: %s seconds", round(perf_counter() - start_time, 2))
    logger_all.info("----------   STOP STOP STOP  ----------")
    logger.info("")


if __name__ == "__main__":
    sys.exit(main())
