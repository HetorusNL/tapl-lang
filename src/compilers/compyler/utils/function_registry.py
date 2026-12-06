#!/usr/bin/env python
#
# Copyright (c) 2026 Tim Klein Nijenhuis <tim@hetorus.nl>
#
# This file is part of compyler, a TAPL compiler.


from compyler.utils.function_declaration import FunctionDeclaration


class FunctionRegistry:
    def __init__(self):
        self.registry: dict[str, FunctionDeclaration] = {}

    def add_function(self, function_declaration: FunctionDeclaration):
        function_name: str = function_declaration.function_name
        assert function_name not in self.registry
        self.registry[function_name] = function_declaration

    def get_function(self, function_name: str) -> FunctionDeclaration | None:
        return self.registry.get(function_name)

    def function_exists(self, function_name: str) -> bool:
        return function_name in self.registry

    def function_is_callable(self, function_name: str, return_type: str, arguments: list[str]) -> bool:
        if function_name not in self.registry:
            return False
        function_declaration: FunctionDeclaration = self.registry[function_name]
        return function_declaration.is_callable(return_type, arguments)
