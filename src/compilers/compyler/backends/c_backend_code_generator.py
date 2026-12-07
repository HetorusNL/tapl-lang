#!/usr/bin/env python
#
# Copyright (c) 2026 Tim Klein Nijenhuis <tim@hetorus.nl>
#
# This file is part of compyler, a TAPL compiler.

from pathlib import Path
from typing import TYPE_CHECKING

from compyler.backends.c_backend_expression_visitor import CBackendExpressionVisitor
from compyler.backends.c_backend_state import CBackendState
from compyler.backends.c_backend_statement_visitor import CBackendStatementVisitor
from compyler.errors.tapl_error import TaplError

if TYPE_CHECKING:
    from compyler.types.types import Types
    from compyler.utils.ast_collection import AstCollection


class CBackendCodeGenerator:
    def __init__(self, ast_collection: AstCollection, build_folder: Path, header_folder: Path, templates_folder: Path):
        # store the passed objects in the class
        self._ast_collection: AstCollection = ast_collection
        self._build_folder: Path = build_folder
        self._header_folder: Path = header_folder
        self._templates_folder: Path = templates_folder

        # extract the types of the main module (last AST) for the basic types and list types
        self._types: Types = ast_collection.asts[-1].types

        # create the state and the visitors for the C backend
        self._state = CBackendState(self._types)
        self._expression_visitor = CBackendExpressionVisitor(self._state)
        self._statement_visitor = CBackendStatementVisitor(self._state, self._expression_visitor)

    def get_main_file(self) -> Path:
        return self._build_folder / "main.c"

    def generate(self) -> None:
        # generate the utility functions
        self._write_utility_functions()

        # also generate the typedefs for all builtin basic types
        self._write_basic_type_header()
        self._write_array_type_header()
        self._write_list_type_header()

        # loop through the statements of all ASTs in the AstCollection and generate code for each of them
        # the visitors store the generated code in the state
        errors: list[TaplError] = []
        for statement in self._ast_collection.iter():
            try:
                if line := statement.accept(self._statement_visitor):
                    self._state.main_lines.append(line)
            except TaplError as e:
                errors.append(e)

        # if we have errors, log them and exit
        if errors:
            [print(e) for e in errors]
            exit(1)

        # write the classes to the classes c file
        self._write_classes()

        # write the enum types to the enums c file
        self._write_enums()

        # write the functions to the functions c file
        self._write_functions()

        # write the main c file with the code
        self._write_main_file()

    def _write_utility_functions(self) -> None:
        utility_functions_file: Path = self._header_folder / "utility_functions.h"

        lines: list[str] = [
            "#pragma once\n",
            "\n",
            "// include the needed system headers\n",
            "#include <stdarg.h>\n",
            "#include <stdio.h>\n",
            "#include <stdlib.h>\n",
            "\n",
            '#define RED "\\x1b[31m"\n',
            '#define GRN "\\x1b[32m"\n',
            '#define YEL "\\x1b[33m"\n',
            '#define BLU "\\x1b[34m"\n',
            '#define MAG "\\x1b[35m"\n',
            '#define CYN "\\x1b[36m"\n',
            '#define WHT "\\x1b[37m"\n',
            '#define RESET "\\x1b[0m"\n',
            "\n",
            "void panic(const char* format, ...) {\n",
            "    va_list args;\n",
            "    va_start(args, format);\n",
            '    fprintf(stderr, RED "panic: "); // setup the printer to print the panic message in RED\n',
            "    vfprintf(stderr, format, args);  // print the panic message (with optional arguments)\n",
            '    fprintf(stderr, "!\\n" RESET);  // finish the printer message and reset the console formatting\n',
            "    exit(1);\n",
            "}\n",
        ]

        with open(utility_functions_file, "w") as f:
            f.writelines(lines)

    def _write_basic_type_header(self) -> None:
        # add the strings to be added to the types header
        lines: list[str] = [
            "#pragma once\n",
            "\n",
            "#include <stdbool.h>\n",
            "#include <stdint.h>\n",
            "\n",
            "// typedefs for the builtin basic types defined in TAPL\n",
        ]

        # formulate the typedefs for the basic types used in TAPL
        for type_ in self._types.simple_types.values():
            if type_.is_basic_type:
                # only add the type if it has a different name in c
                if type_.underlying_type != type_.keyword:
                    lines.append(f"typedef {type_.underlying_type} {type_.keyword};\n")

        # write the content to the file
        types_header: Path = self._header_folder / "types.h"
        with open(types_header, "w") as f:
            f.writelines(lines)

    def _write_array_type_header(self) -> None:
        # add the strings to be added to the types header
        lines: list[str] = [
            "#pragma once\n",
            "\n",
            "// include the needed system headers\n",
            "#include <stdlib.h>\n",
            "#include <string.h>\n",
            "\n",
            "// also include the needed TAPL headers\n",
            "#include <tapl_headers/types.h>\n",
            "#include <tapl_headers/utility_functions.h>\n",
            "\n",
        ]

        # for every array type, add the filled in template to the source lines
        for type_ in self._types.array_types.values():
            # read the lines from the template
            with open(self._templates_folder / "array.h") as f:
                template_lines: list[str] = f.readlines()
            # replace the "TYPE" text with the actual internal type of the ArrayType
            array_type: str = type_.inner_type.keyword
            template_lines = [line.replace("TYPE", array_type) for line in template_lines]
            lines.extend(template_lines)

        # write the content to the file
        array_header: Path = self._header_folder / "array.h"
        with open(array_header, "w") as f:
            f.writelines(lines)

    def _write_list_type_header(self) -> None:
        # add the strings to be added to the types header
        lines: list[str] = [
            "#pragma once\n",
            "\n",
            "// include the needed system headers\n",
            "#include <stdio.h>\n",
            "#include <stdlib.h>\n",
            "\n",
            "// also include the needed TAPL headers\n",
            "#include <tapl_headers/types.h>\n",
            "#include <tapl_headers/utility_functions.h>\n",
            "\n",
        ]

        # for every list type, add the filled in template to the source lines
        for type_ in self._types.list_types.values():
            # read the lines from the template
            with open(self._templates_folder / "list.h") as f:
                template_lines: list[str] = f.readlines()
            # replace the "TYPE" text with the actual internal type of the ListType
            list_type: str = type_.inner_type.keyword
            template_lines = [line.replace("TYPE", list_type) for line in template_lines]
            lines.extend(template_lines)

        # write the content to the file
        list_header: Path = self._header_folder / "list.h"
        with open(list_header, "w") as f:
            f.writelines(lines)

    def _write_classes(self) -> None:
        classes_file: Path = self._header_folder / "classes.h"

        initial_lines: list[str] = [
            "#pragma once\n",
            "\n",
            "// include the needed system headers\n",
            "#include <stdio.h>\n",
            "\n",
            "// also include the needed TAPL headers\n",
            "#include <tapl_headers/types.h>\n",
            "\n",
            "// class objects\n",
        ]
        declaration_lines: list[str] = [
            "\n",
            "// class method declarations\n",
        ]
        definition_lines: list[str] = [
            "\n",
            "// class method definitions\n",
        ]

        with open(classes_file, "w") as f:
            f.writelines(initial_lines)
            f.writelines(self._state.class_objects)
            f.writelines(declaration_lines)
            f.writelines(self._state.class_method_declarations)
            f.writelines(definition_lines)
            f.writelines(self._state.class_method_definitions)

    def _write_enums(self) -> None:
        enums_file: Path = self._header_folder / "enums.h"

        initial_lines: list[str] = [
            "#pragma once\n",
            "\n",
            "// enum type definitions\n",
        ]
        enum_to_string_lines: list[str] = [
            "\n",
            "// enum to string function definitions\n",
        ]

        with open(enums_file, "w") as f:
            f.writelines(initial_lines)
            f.writelines(self._state.enum_definitions)
            f.writelines(enum_to_string_lines)
            f.writelines(self._state.enum_to_string_definitions)

    def _write_functions(self) -> None:
        functions_file: Path = self._header_folder / "functions.h"

        initial_lines: list[str] = [
            "#pragma once\n",
            "\n",
            "// include the needed system headers\n",
            "#include <stdio.h>\n",
            "\n",
            "// also include the needed TAPL headers\n",
            "#include <tapl_headers/types.h>\n",
            "\n",
            "// function declarations\n",
        ]
        definition_lines: list[str] = [
            "\n",
            "// function definitions\n",
        ]

        with open(functions_file, "w") as f:
            f.writelines(initial_lines)
            f.writelines(self._state.function_declarations)
            f.writelines(definition_lines)
            f.writelines(self._state.function_definitions)

    def _write_main_file(self) -> None:
        initial_lines: list[str] = [
            "// include the needed system headers\n",
            "#include <stdio.h>\n",
            "\n",
            "// also include the needed TAPL headers\n",
            "#include <tapl_headers/array.h>\n",
            "#include <tapl_headers/classes.h>\n",
            "#include <tapl_headers/enums.h>\n",
            "#include <tapl_headers/file.h>\n",
            "#include <tapl_headers/functions.h>\n",
            "#include <tapl_headers/list.h>\n",
            "#include <tapl_headers/types.h>\n",
            "\n",
            "int main(int argc, char** argv) {\n",
        ]

        with open(self.get_main_file(), "w") as f:
            f.writelines(initial_lines)
            f.writelines(self._state.main_lines)
            f.write("}\n")
