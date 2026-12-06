#!/usr/bin/env python
#
# Copyright (c) 2026 Tim Klein Nijenhuis <tim@hetorus.nl>
#
# This file is part of compyler, a TAPL compiler.


class FunctionDeclaration:
    def __init__(self, function_name: str, return_type: str, arguments: list[str]):
        self.function_name: str = function_name
        self.return_type: str = return_type
        self.arguments: list[str] = arguments  # empty argument in the list means 'any'

    def is_callable(self, provided_return_type: str, provided_arguments: list[str]) -> bool:
        # check that the return type is correct
        if self.return_type != provided_return_type:
            return False

        # for all arguments, check exact match, or empty argument in class (any)
        for arg_declared, arg_provided in zip(self.arguments, provided_arguments):
            # allow 'any' arguments
            if arg_declared == "":
                continue
            # check that the argument types match
            if arg_declared != arg_provided:
                return False

        return True
