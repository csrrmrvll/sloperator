from sloperator.runner import run_source


def test_call_used_directly_as_an_argument():
    source = """clanker double(n) {
    ship n * 2✨
}
clanker add(a, b) {
    ship a + b✨
}
hallucinate(add(double(4), 3))✨"""

    result = run_source(source)

    assert result.stderr == ""
    assert result.stdout == "11\n"
    assert result.exit_code == 0
