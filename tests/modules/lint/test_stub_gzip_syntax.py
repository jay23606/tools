from types import SimpleNamespace

import pytest

from nf_core.modules.lint.module_tests import _check_stub_gzip_syntax


@pytest.mark.parametrize(
    ("command", "valid"),
    [
        ('echo "" | gzip > output.gz', True),
        ("echo | gzip > output.gz", True),
        ("echo '' | gzip > output.gz", True),
        ('echo "stub" | gzip > output.gz', False),
        ("touch output.gz", False),
        ("not_echo | gzip > output.gz", False),
    ],
)
def test_stub_gzip_syntax(tmp_path, command, valid):
    main_nf = tmp_path / "main.nf"
    main_nf.write_text(f'stub:\n"""\n{command}\n"""\n')
    module = SimpleNamespace(main_nf=main_nf, failed=[], passed=[])

    _check_stub_gzip_syntax(module)

    assert bool(module.failed) is not valid
    assert bool(module.passed) is valid
