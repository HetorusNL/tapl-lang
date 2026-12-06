#!/usr/bin/env python
#
# Copyright (c) 2026 Tim Klein Nijenhuis <tim@hetorus.nl>
#
# This file is part of compyler, a TAPL compiler.

from compyler.types.type import Type
from compyler.utils.function_declaration import FunctionDeclaration
from compyler.utils.function_registry import FunctionRegistry


class ArrayType(Type, FunctionRegistry):
    def __init__(self, inner_type: Type):
        # create a simple type interface of this array type
        Type.__init__(self, self.get_keyword(inner_type))
        # initialize the function registry
        FunctionRegistry.__init__(self)
        # store the inner type
        self.inner_type: Type = inner_type

        # store the callable functions in the function registry
        self.add_function(FunctionDeclaration("size", "u64", []))
        self.add_function(FunctionDeclaration("get", inner_type.keyword, ["u64"]))
        self.add_function(FunctionDeclaration("set", "bool", ["u64", inner_type.keyword]))

    @property
    def name(self) -> str:
        inner_type_name: str = self.inner_type.name
        return f"array_{inner_type_name}{self.reference()}"

    @classmethod
    def get_keyword(cls, inner_type: Type) -> str:
        """creates the keyword of a array type based on its inner type"""
        return f"array[{inner_type.keyword}]"
