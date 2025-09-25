import argparse
import secrets
import string
import json
import os
import logging
import sys
import validators

STORAGE_FILE = "url_shortener_storage.json"
CODE_LENGTH = 8
MAX_RETRIES = 1000
LOGGER = logging.getLogger(__name__)


# Load URL storage from a JSON file, or create an empty storage if the file doesn't exist or is invalid
def _load_storage() -> dict:
    if os.path.exists(STORAGE_FILE):
        with open(STORAGE_FILE, "r") as file:
            try:
                return json.load(file)
            except json.JSONDecodeError:
                return {}
    return {}


# Save URL storage to a JSON file
def _save_storage(storage: dict) -> None:
    with open(STORAGE_FILE, "w+", encoding="utf-8") as file:
        json.dump(storage, file, ensure_ascii=False, indent=2)


# Generate a random short code
def _generate_code(length: int = CODE_LENGTH) -> str:
    return ''.join(secrets.choice(
        string.ascii_letters + string.digits) for _ in range(length))


# Shorten a URL and store it in the storage
def _shorten_url(url: str, length: int, storage: dict) -> str:
    for _ in range(MAX_RETRIES):
        generated_code = _generate_code(length)
        if generated_code not in storage:
            storage[generated_code] = url
            _save_storage(storage)
            return generated_code
    raise RuntimeError(
        f"Failed to generate a unique code after {MAX_RETRIES} attempts.")


# Resolve a short code to its original URL
def _resolve_code(code: str, storage: dict) -> str:
    if code in storage:
        return storage[code]
    else:
        raise ValueError("Code not found.")


# List all stored URLs
def _list_storage(storage: dict) -> None:
    if not storage:
        LOGGER.info("No URLs have been shortened yet.")
        return
    for code, url in storage.items():
        LOGGER.info(f"{code}: {url}")


def run(args_to_process=None) -> None:
    logging.basicConfig(level=logging.INFO)

    parser = argparse.ArgumentParser(description="URL Shortener")
    subparsers = parser.add_subparsers(
        dest="command", required=True)

    # Shorten command
    parser_shorten = subparsers.add_parser("shorten", help="Shorten a URL")
    parser_shorten.add_argument("url", help="The long URL to shorten")
    parser_shorten.add_argument("--length", type=int, default=CODE_LENGTH,
                                help="Length of the generated short code")

    # Resolve command
    parser_resolve = subparsers.add_parser(
        "resolve", help="Resolve a short code")
    parser_resolve.add_argument("code", help="The short code to resolve")

    # List command
    _ = subparsers.add_parser("list", help="List all short codes")

    # Setup arguments and storage
    args = parser.parse_args(args_to_process)
    storage = _load_storage()

    # Validate arguments
    if (args.command == "shorten" and not validators.url(args.url)):
        raise ValueError("Invalid URL.")
    if (args.command == "resolve" and len(args.code) != CODE_LENGTH):
        raise ValueError(
            f"Invalid code. Code must be {CODE_LENGTH} characters long")
    if (args.command == "list" and not storage):
        LOGGER.info("No URLs have been shortened yet.")
        return

    # Handle commands
    if args.command == "shorten":
        shortened_code = _shorten_url(args.url, args.length, storage)
        LOGGER.info("Shortened URL code: %s", shortened_code)

        # For Testing purposes, return the shortened code
        return shortened_code
    elif args.command == "resolve":
        resolved_url = _resolve_code(args.code, storage)
        LOGGER.info("Original URL: %s", resolved_url)

        # For Testing purposes, return the resolved URL
        return resolved_url
    elif args.command == "list":
        _list_storage(storage)
        return storage


if __name__ == "__main__":
    try:
        run()
    except ValueError as e:
        LOGGER.error("%s: %s", e.__class__.__name__, e)
        sys.exit(1)
