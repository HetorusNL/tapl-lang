#!/usr/bin/env python
#
# Copyright (c) 2026 Tim Klein Nijenhuis <tim@hetorus.nl>
#
# This file is part of compyler, a TAPL compiler.

from typing import TYPE_CHECKING

from compyler.visitors.base_statement_visitor import BaseStatementVisitor

if TYPE_CHECKING:
    from compyler.statements.array_statement import ArrayStatement
    from compyler.statements.assignment_statement import AssignmentStatement
    from compyler.statements.break_statement import BreakStatement
    from compyler.statements.breakall_statement import BreakallStatement
    from compyler.statements.case_statement import CaseStatement
    from compyler.statements.class_statement import ClassStatement
    from compyler.statements.continue_statement import ContinueStatement
    from compyler.statements.default_statement import DefaultStatement
    from compyler.statements.enum_statement import EnumStatement
    from compyler.statements.expression_statement import ExpressionStatement
    from compyler.statements.fallthrough_statement import FallthroughStatement
    from compyler.statements.for_loop_statement import ForLoopStatement
    from compyler.statements.function_statement import FunctionStatement
    from compyler.statements.if_statement import IfStatement
    from compyler.statements.import_statement import ImportStatement
    from compyler.statements.lifecycle_statement import LifecycleStatement
    from compyler.statements.list_statement import ListStatement
    from compyler.statements.module_statement import ModuleStatement
    from compyler.statements.panic_statement import PanicStatement
    from compyler.statements.print_statement import PrintStatement
    from compyler.statements.return_if_value_statement import ReturnIfValueStatement
    from compyler.statements.return_statement import ReturnStatement
    from compyler.statements.switch_statement import SwitchStatement
    from compyler.statements.var_decl_statement import VarDeclStatement
    from compyler.visitors.base_expression_visitor import BaseExpressionVisitor


class VerifyTypesStatementVisitor(BaseStatementVisitor[None]):
    def __init__(self, expression_visitor: BaseExpressionVisitor[None]):
        self._expression_visitor: BaseExpressionVisitor[None] = expression_visitor

    def visit_array_statement(self, statement: ArrayStatement) -> None:
        statement.size.accept(self._expression_visitor)

    def visit_assignment_statement(self, statement: AssignmentStatement) -> None:
        statement.expression.accept(self._expression_visitor)
        statement.value.accept(self._expression_visitor)

    def visit_break_statement(self, statement: BreakStatement) -> None:
        pass  # nothing to check in a BreakStatement

    def visit_breakall_statement(self, statement: BreakallStatement) -> None:
        pass  # nothing to check in a BreakallStatement

    def visit_case_statement(self, statement: CaseStatement) -> None:
        statement.expression.accept(self._expression_visitor)
        for stm in statement.statements:
            stm.accept(self)

    def visit_class_statement(self, statement: ClassStatement) -> None:
        if statement.constructor:
            statement.constructor.accept(self)
        if statement.destructor:
            statement.destructor.accept(self)
        for function in statement.functions:
            function.accept(self)
        for variable in statement.variables:
            variable.accept(self)

    def visit_continue_statement(self, statement: ContinueStatement) -> None:
        pass  # nothing to check in a ContinueStatement

    def visit_default_statement(self, statement: DefaultStatement) -> None:
        for stm in statement.statements:
            stm.accept(self)

    def visit_enum_statement(self, statement: EnumStatement) -> None:
        # create a new scope for the enum entries
        for entry in statement.get_entries():
            entry.string_value.accept(self._expression_visitor)
            entry.value.accept(self._expression_visitor)

    def visit_expression_statement(self, statement: ExpressionStatement) -> None:
        statement.expression.accept(self._expression_visitor)

    def visit_fallthrough_statement(self, statement: FallthroughStatement) -> None:
        pass  # nothing to check in a FallthroughStatement

    def visit_for_loop_statement(self, statement: ForLoopStatement) -> None:
        if statement.check:
            statement.check.accept(self._expression_visitor)
        if statement.init:
            statement.init.accept(self)
        if statement.loop:
            statement.loop.accept(self)
        for stm in statement.statements:
            stm.accept(self)

    def visit_function_statement(self, statement: FunctionStatement) -> None:
        for stm in statement.statements:
            stm.accept(self)

    def visit_if_statement(self, statement: IfStatement) -> None:
        for expression, stmlist in statement.else_if_statement_blocks:
            expression.accept(self._expression_visitor)
            for stm in stmlist:
                stm.accept(self)
        if statement.else_statements:
            for stm in statement.else_statements:
                stm.accept(self)
        statement.expression.accept(self._expression_visitor)
        for stm in statement.statements:
            stm.accept(self)

    def visit_import_statement(self, statement: ImportStatement) -> None:
        pass  # nothing to check in an ImportStatement

    def visit_lifecycle_statement(self, statement: LifecycleStatement) -> None:
        for stm in statement.statements:
            stm.accept(self)

    def visit_list_statement(self, statement: ListStatement) -> None:
        pass  # nothing to check in a ListStatement

    def visit_module_statement(self, statement: ModuleStatement) -> None:
        pass  # nothing to check in a ModuleStatement

    def visit_panic_statement(self, statement: PanicStatement) -> None:
        statement.value.accept(self._expression_visitor)

    def visit_print_statement(self, statement: PrintStatement) -> None:
        statement.value.accept(self._expression_visitor)

    def visit_return_if_value_statement(self, statement: ReturnIfValueStatement) -> None:
        if statement.value:
            statement.value.accept(self._expression_visitor)
        for expression in statement.expressions:
            expression.accept(self._expression_visitor)

    def visit_return_statement(self, statement: ReturnStatement) -> None:
        if statement.value:
            statement.value.accept(self._expression_visitor)

    def visit_switch_statement(self, statement: SwitchStatement) -> None:
        statement.expression.accept(self._expression_visitor)
        for case_statement in statement.case_statements:
            case_statement.accept(self)

    def visit_var_decl_statement(self, statement: VarDeclStatement) -> None:
        if statement.initial_value:
            statement.initial_value.accept(self._expression_visitor)
