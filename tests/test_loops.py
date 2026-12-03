from sloperator.runner import run_source


def test_ralph_checks_the_condition_before_the_first_iteration():
    source = """ralph ❌ {
    hallucinate(“never”)✨
}
"""
    result = run_source(source)
    assert result.stdout == ""
