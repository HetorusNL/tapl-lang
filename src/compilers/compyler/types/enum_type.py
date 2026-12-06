#!/usr/bin/env python
#
# Copyright (c) 2026 Tim Klein Nijenhuis <tim@hetorus.nl>
#
# This file is part of compyler, a TAPL compiler.

from compyler.types.type import Type
from compyler.utils.function_declaration import FunctionDeclaration
from compyler.utils.function_registry import FunctionRegistry


class EnumType(Type, FunctionRegistry):
    def __init__(self, keyword: str):
        # create a simple super class for this enum type
        Type.__init__(self, keyword)
        # initialize the function registry
        FunctionRegistry.__init__(self)
        # store the variables in the class
        self.is_reference = True

        # store the callable functions in the function registry
        self.add_function(FunctionDeclaration("to_string", "string", []))
