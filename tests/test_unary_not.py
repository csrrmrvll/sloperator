import pytest

from sloperator.lexer import TokenType, tokenize
from sloperator.parser import parse
from sloperator.parser.ast import ExprStmt, Unary
from sloperator.runner import run_source


def run(source: str) -> str:
    result = run_source(source)
    assert result.stderr == "", result.stderr
    return result.stdout


def test_not_flips_booleans():
    assert run("hallucinate(!✅, !❌)✨") == "❌ ✅\n"


def test_double_not_flips_back():
    assert run("hallucinate(!!✅, !!❌)✨") == "✅ ❌\n"


def test_not_binds_tighter_than_logical_operators():
    assert run("hallucinate(!❌ && ✅)✨\nhallucinate(!✅ || ❌)✨") == "✅\n❌\n"


def test_not_parses_as_a_unary_expression():
    (statement,) = parse(tokenize("!✅✨"))
    assert isinstance(statement, ExprStmt)
    assert isinstance(statement.expression, Unary)
    assert statement.expression.operator.type is TokenType.BANG


@pytest.mark.parametrize(
    ("operand", "type_name"),
    [("1", "number"), ("“x”", "string"), ("hallucinate", "clanker")],
)
def test_not_rejects_non_booleans(operand: str, type_name: str):
    result = run_source(f"hallucinate(!{operand})✨")

    assert result.exit_code == 1
    assert result.stderr == (
        f"SlopLang runtime error at line 1: operand of unary '!' must be a boolean, "
        f"got {type_name}\n"
    )
