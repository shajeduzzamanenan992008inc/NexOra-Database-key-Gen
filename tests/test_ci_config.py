import re
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
DEPENDABOT_CONFIG = ROOT / ".github" / "dependabot.yml"


def test_dependabot_configures_only_existing_manifest_ecosystems():
    config = DEPENDABOT_CONFIG.read_text(encoding="utf-8")

    ecosystems = re.findall(r'- package-ecosystem: "([^"]+)"', config)
    assert ecosystems == ["github-actions", "pip"]
    assert (ROOT / "requirements.txt").is_file()
    workflows = ROOT / ".github" / "workflows"
    assert any(workflows.glob("*.yml")) or any(workflows.glob("*.yaml"))


def test_dependabot_update_directories_use_repository_roots():
    config = DEPENDABOT_CONFIG.read_text(encoding="utf-8")

    for ecosystem in ("github-actions", "pip"):
        match = re.search(
            rf'- package-ecosystem: "{ecosystem}"(?P<block>(?:\n(?!  - package-ecosystem: ).*)*)',
            config,
        )
        assert match is not None
        assert 'directory: "/"' in match.group("block")
        assert "/**/*" not in match.group("block")
