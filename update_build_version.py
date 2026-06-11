"""
Update the build version number in build configuration files.

Reads the build version from the "BuildNum" environment variable and writes it
into the SConstruct and VERSION files under "$SourcePath/develop/global/src".
"""

import os
import re
import sys
import logging


logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
logger = logging.getLogger(__name__)


def update_version_in_file(file_path, pattern, replacement):
    """Replace the version number in a file.

    Args:
        file_path: Absolute path to the file to update.
        pattern: Compiled regex matching the version line.
        replacement: Replacement string.

    Returns:
        Number of substitutions made.

    Raises:
        FileNotFoundError: If the target file does not exist.
    """
    if not os.path.isfile(file_path):
        raise FileNotFoundError(f"Target file not found: {file_path}")

    with open(file_path, "r") as fin:
        contents = fin.read()

    new_contents, count = pattern.subn(replacement, contents)

    if count == 0:
        logger.warning("No version line matched in %s; file left unchanged.", file_path)
        return 0

    temp_path = file_path + ".tmp"
    with open(temp_path, "w") as fout:
        fout.write(new_contents)

    os.replace(temp_path, file_path)

    logger.info("Updated %d line(s) in %s", count, file_path)
    return count


def main():
    """Read config from the environment and update both target files."""
    try:
        build_num = os.environ["BuildNum"]
        source_path = os.environ["SourcePath"]
    except KeyError as exc:
        logger.error("Required environment variable missing: %s", exc)
        return 1

    if not build_num.isdigit():
        logger.error("BuildNum must be a positive integer, got: %r", build_num)
        return 1

    src_dir = os.path.join(source_path, "develop", "global", "src")

    targets = [
        (
            os.path.join(src_dir, "SConstruct"),
            re.compile(r"point\s*=\s*\d+"),
            f"point={build_num}",
        ),
        (
            os.path.join(src_dir, "VERSION"),
            re.compile(r"ADLMSDK_VERSION_POINT\s*=\s*\d+"),
            f"ADLMSDK_VERSION_POINT={build_num}",
        ),
    ]

    for file_path, pattern, replacement in targets:
        try:
            update_version_in_file(file_path, pattern, replacement)
        except (FileNotFoundError, OSError) as exc:
            logger.error("Failed to update %s: %s", file_path, exc)
            return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
