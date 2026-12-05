from pathlib import Path
from types import SimpleNamespace

from nf_core.modules.lint.module_tests import _check_stub_gzip_syntax


def _lint_stub(tmp_path: Path, commands: list[str]) -> SimpleNamespace:
    main_nf = tmp_path / "main.nf"
    command_lines = "\n".join(f"    {command}" for command in commands)
    main_nf.write_text(f'process example {{\n    stub:\n    """\n{command_lines}\n    """\n}}\n')
    module = SimpleNamespace(main_nf=main_nf, failed=[], passed=[])
    _check_stub_gzip_syntax(module)
    return module


def test_stub_gzip_accepts_echo_with_optional_empty_argument(tmp_path: Path) -> None:
    module = _lint_stub(
        tmp_path,
        [
            "echo | gzip > no_argument.gz",
            'echo "" | gzip > double_quoted.gz',
            "echo '' | gzip > single_quoted.gz",
        ],
    )

    assert not module.failed
    assert any(result[1] == "test_stub_gzip_syntax" for result in module.passed)


def test_stub_gzip_still_rejects_nonempty_echo_and_touch(tmp_path: Path) -> None:
    module = _lint_stub(
        tmp_path,
        ['echo "data" | gzip > nonempty.gz', "touch empty.gz"],
    )

    assert not module.passed
    assert len(module.failed) == 1
    assert module.failed[0][1] == "test_stub_gzip_syntax"
