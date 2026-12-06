#!/usr/bin/env python
#
# Copyright (c) 2026 Tim Klein Nijenhuis <tim@hetorus.nl>
#
# This file is part of compyler, a TAPL compiler.

from typing import TYPE_CHECKING

from compyler.statements.statement import Statement

if TYPE_CHECKING:
    from compyler.expressions.expression import Expression
    from compyler.tokens.token import Token
    from compyler.utils.source_location import SourceLocation
    from compyler.visitors.base_statement_visitor import BaseStatementVisitor


class PanicStatement(Statement):
    def __init__(self, token: Token, value: Expression):
        source_location: SourceLocation = token.source_location + value.source_location
        super().__init__(source_location)
        self.value: Expression = value

    def accept[T](self, visitor: BaseStatementVisitor[T]) -> T:
        return visitor.visit_panic_statement(self)

    def __str__(self) -> str:
        return f"panic({self.value.__str__()})"

    def __repr__(self) -> str:
        return f"<PanicStatement: location {self.source_location}, {self.value.__repr__()}>"
