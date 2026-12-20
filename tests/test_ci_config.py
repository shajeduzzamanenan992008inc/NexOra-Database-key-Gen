import re
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
DEPENDABOT_CONFIG = ROOT / ".github" / "dependabot.yml"


def test_dependabot_does_not_configure_dotnet_ecosystems():
    config = DEPENDABOT_CONFIG.read_text(encoding="utf-8")

    assert 'package-ecosystem: "nuget"' not in config
    assert 'package-ecosystem: "dotnet-sdk"' not in config


def test_dependabot_conda_and_julia_blocks_omit_unsupported_exclude_paths():
    config = DEPENDABOT_CONFIG.read_text(encoding="utf-8")

    for ecosystem in ("conda", "julia"):
        match = re.search(
            rf'- package-ecosystem: "{ecosystem}"(?P<block>(?:\n(?!  - package-ecosystem: ).*)*)',
            config,
        )
        assert match is not None
        assert "exclude-paths" not in match.group("block")
