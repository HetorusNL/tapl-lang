#!/usr/bin/env python
#
# Copyright (c) 2026 Tim Klein Nijenhuis <tim@hetorus.nl>
#
# This file is part of compyler, a TAPL compiler.

from pathlib import Path
from typing import TYPE_CHECKING

from compyler.types.character_type import CharacterType
from compyler.types.enum_type import EnumType
from compyler.types.numeric_type import NumericType
from compyler.types.numeric_type_type import NumericTypeType
from compyler.types.ptr_type import PtrType
from compyler.types.type import Type
from compyler.utils.colors import Colors

if TYPE_CHECKING:
    from compyler.expressions.expression import Expression
    from compyler.utils.source_location import SourceLocation


class Utils:
    """Utility class with several class methods"""

    @classmethod
    def get_source_line_number(cls, source_location: SourceLocation | None) -> int:
        # initial check if a valid SourceLocation is passed
        if not source_location or source_location.start < 0:
            return -1

        # read the entire file info a string
        with open(source_location.filename) as f:
            content: str = f.read()

        # sanity check that the SourceLocation start is within the file
        if source_location.start > len(content):
            return -1

        # return the number of newlines until the SourceLocation start
        location_start: int = source_location.start
        return content[:location_start].count("\n") + 1

    @classmethod
    def get_source_line(cls, filename: Path, line: int):
        no_source: str = f"<no source code line available>"
        # initial check if a valid line is passed
        if line < 0:
            return no_source

        # read the file into lines
        with open(filename) as f:
            lines: list[str] = f.readlines()

        # check if the line number exists in the file, return the correct line or error
        if line <= len(lines):
            return lines[line - 1].removesuffix("\n")
        else:
            error = f"[ internal compiler error! (line {line} not found in source) ]"
            return f"{Colors.BOLD}{Colors.RED}{error}{Colors.RESET} {no_source}"

    @classmethod
    def get_source_text(cls, source_location: SourceLocation) -> str:
        filename: Path = source_location.filename

        # read the entire file info a string
        with open(filename) as f:
            content: str = f.read()

        # sanity check that the SourceLocation start is within the file
        error: str = f"SourceLocation start {source_location.start} is outside the file {filename}"
        assert source_location.start < len(content), error
        source_location_end: int = source_location.start + source_location.length
        error = f"SourceLocation end {source_location_end} is outside the file {filename}"
        assert source_location_end <= len(content), error

        # return the source text within the SourceLocation
        location_start: int = source_location.start
        return content[location_start:source_location_end]

    @classmethod
    def get_type_format_string(cls, expression: Expression) -> str:
        type_: Type = expression.type_
        match type_:
            case CharacterType():
                return f"%c"
            case EnumType():
                return f"%d"
            case NumericType():
                # depending on the size of the type, add 'l' to the format
                long: str = "l" if type_.num_bits > 32 else ""
                match type_.numeric_type_type:
                    case NumericTypeType.SIGNED:
                        return f"%{long}d"
                    case NumericTypeType.UNSIGNED:
                        return f"%{long}u"
                    case NumericTypeType.FLOATING_POINT:
                        return f"%{long}f"
            case PtrType():
                return f"%p"
            case Type():
                if type_.name == "string":
                    return f"%s"
                elif type_.name == "null":
                    return f"%p"

                # in case of an error, lazy import AstError to avoid circular imports
                from compyler.errors.ast_error import AstError

                raise AstError(f"no formatter specified for type {type_}!", expression.source_location)
            case _:
                # in case of an error, lazy import AstError to avoid circular imports
                from compyler.errors.ast_error import AstError

                raise AstError(f"no formatter specified for {type_}!", expression.source_location)

    @classmethod
    def escape_string(cls, string: str) -> str:
        string = string.replace('"', '\\"')
        return string

    @classmethod
    def null_value(cls) -> str:
        return f"NULL"
