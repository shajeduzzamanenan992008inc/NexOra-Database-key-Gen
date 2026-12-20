from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
DEPENDABOT_CONFIG = ROOT / ".github" / "dependabot.yml"


def test_dependabot_does_not_configure_dotnet_ecosystems():
    config = DEPENDABOT_CONFIG.read_text(encoding="utf-8")

    assert 'package-ecosystem: "nuget"' not in config
    assert 'package-ecosystem: "dotnet-sdk"' not in config
