#!/usr/bin/env python
#
# Copyright (c) 2026 Tim Klein Nijenhuis <tim@hetorus.nl>
#
# This file is part of compyler, a TAPL compiler.

from pathlib import Path
from typing import TYPE_CHECKING

from compyler.errors.tapl_error import TaplError
from compyler.utils.colors import Colors
from compyler.utils.utils import Utils

if TYPE_CHECKING:
    from compyler.utils.source_location import SourceLocation


class AstError(TaplError):
    def __init__(self, message: str, source_location: SourceLocation | None):
        # extract the source code line and line number from the file
        line: int = Utils.get_source_line_number(source_location)
        # TODO: refactor this to AstError (with SL) and InternalCompilerError (without SL)
        filename: Path = source_location.filename if source_location else Path()
        source_line: str = Utils.get_source_line(filename, line)

        # check for internal compiler error (no SourceLocation)
        if not source_location:
            error: str = f"[ internal compiler error! (no source location found) ]"
            error: str = f"{Colors.BOLD}{Colors.RED}{error}{Colors.RESET}"
            source_line = f"{error} {source_line}"

        # construct the separate sections of the error message
        newline: str = f"{Colors.RESET}\n"
        file_path: str = f"{Colors.BOLD}{filename}:{line}:{Colors.RESET}"
        error: str = f"{Colors.BOLD}{Colors.RED}error:{Colors.RESET}"

        # construct the error message itself
        error_str: str = f"{newline}{file_path} {error} {message}\n"
        error_str += f"{line:>4d} | {source_line}"

        # pass it to the base class
        super().__init__(error_str)
