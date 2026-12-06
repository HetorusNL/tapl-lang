#!/usr/bin/env python
#
# Copyright (c) 2026 Tim Klein Nijenhuis <tim@hetorus.nl>
#
# This file is part of compyler, a TAPL compiler.

from enum import Enum


class TokenType(Enum):
    # single character tokens
    BRACE_CLOSE = "}"
    BRACE_OPEN = "{"
    BRACKET_CLOSE = "]"
    BRACKET_OPEN = "["
    COLON = ":"
    COMMA = ","
    DOT = "."
    PAREN_CLOSE = ")"
    PAREN_OPEN = "("
    SEMICOLON = ";"
    TILDE = "~"

    # single or double character tokens
    AND = "&"
    AND_AND = "&&"
    DECREMENT = "--"
    EQUAL = "="
    EQUAL_EQUAL = "=="
    GREATER = ">"
    GREATER_EQUAL = ">="
    INCREMENT = "++"
    LESS = "<"
    LESS_EQUAL = "<="
    MINUS = "-"
    MINUS_EQUAL = "-="
    NOT = "!"
    NOT_EQUAL = "!="
    OR = "|"
    OR_OR = "||"
    PLUS = "+"
    PLUS_EQUAL = "+="
    SLASH = "/"
    SLASH_EQUAL = "/="
    STAR = "*"
    STAR_EQUAL = "*="

    # literals
    BLOCK_COMMENT = "<BLOCK_COMMENT>"
    CHARACTER = "<CHARACTER>"
    IDENTIFIER = "<IDENTIFIER>"
    INLINE_COMMENT = "<INLINE_COMMENT>"
    NUMBER = "<NUMBER>"
    TYPE = "<TYPE>"

    # string-related tokens
    STRING_CHARS = "<STRING_CHARS>"
    STRING_END = "<STRING_END>"
    STRING_EXPR_END = "<STRING_EXPR_END>"
    STRING_EXPR_START = "<STRING_EXPR_START>"
    STRING_START = "<STRING_START>"

    # keywords
    ARRAY = "array"
    BREAK = "break"
    BREAKALL = "breakall"
    CASE = "case"
    CLASS = "class"
    CONTINUE = "continue"
    DEFAULT = "default"
    ELSE = "else"
    ENUM = "enum"
    FALLTHROUGH = "fallthrough"
    FALSE = "false"
    FOR = "for"
    IF = "if"
    IMPORT = "import"
    LIST = "list"
    MAKE_PTR = "make_ptr"
    MODULE = "module"
    NULL = "null"
    PANIC = "panic"
    PRINT = "print"
    PRINTLN = "println"
    PTR = "ptr"
    RETURN = "return"
    RETURN_IF_VALUE = "return_if_value"
    SUPER = "super"
    SWITCH = "switch"
    THIS = "this"
    TRUE = "true"
    WHILE = "while"

    # special tokens
    DEDENT = "<DEDENT>"
    ERROR = "<ERROR>"
    INDENT = "<INDENT>"
    NEWLINE = "<NEWLINE>"

    # end of file/input token
    EOF = "<EOF>"
