from __future__ import annotations

import importlib.util
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

# Load provider-independent package from integrations/image-providers
_pkg_dir = ROOT / "integrations" / "image-providers"
_spec = importlib.util.spec_from_file_location(
    "image_providers",
    _pkg_dir / "__init__.py",
    submodule_search_locations=[str(_pkg_dir)],
)
_mod = importlib.util.module_from_spec(_spec)
sys.modules["image_providers"] = _mod
assert _spec and _spec.loader
_spec.loader.exec_module(_mod)

ImageRequest = _mod.ImageRequest
MockImageProvider = _mod.MockImageProvider
ProviderRegistry = _mod.ProviderRegistry
create_default_registry = _mod.create_default_registry

from scripts.build_adapters import build  # noqa: E402
from scripts.score_creative_quality import DIMENSIONS, evaluate_design  # noqa: E402
from scripts.validate_i18n import validate_i18n  # noqa: E402
from scripts.validate_skills import validate_all  # noqa: E402


def test_canonical_skills_valid() -> None:
    errors = validate_all()
    assert errors == [], f"Skill validation errors: {errors}"


def test_i18n_five_languages_complete() -> None:
    errors = validate_i18n()
    assert errors == [], f"i18n validation errors: {errors}"


def test_adapters_compile_cleanly() -> None:
    count = build()
    assert count == 32
    manifest_path = ROOT / "adapters" / "universal" / "skills-manifest.json"
    data = json.loads(manifest_path.read_text(encoding="utf-8"))
    assert data["total_skills"] == 32
    assert (ROOT / "adapters" / "antigravity" / "tm-creative-intelligence" / "SKILL.md").is_file()
    assert (ROOT / "adapters" / "hermes" / "creative" / "tm-creative-intelligence" / "SKILL.md").is_file()
    assert (ROOT / "adapters" / "claude-code" / ".claude" / "skills" / "tm-creative-intelligence" / "SKILL.md").is_file()


def test_provider_independent_registry_and_mock() -> None:
    reg = create_default_registry()
    assert set(reg.list_providers()) == {"hamzad-gateway", "gemini", "openai", "fal", "local-comfyui", "anthropic-vision"}

    mock_reg = ProviderRegistry()
    mock_reg.register(MockImageProvider())
    adapter = mock_reg.select("mock")
    res = adapter.generate(ImageRequest(prompt="Minimalist architectural AI telemetry studio"))
    assert res.success is True
    assert res.provider == "mock"
    assert res.width == 1600
    assert res.height == 900
    assert res.image_bytes is not None


def test_creative_quality_engine_pass_and_fail() -> None:
    good = {k: 8.5 for k in DIMENSIONS}
    report = evaluate_design(good)
    assert report.passed is True
    assert report.weighted_score >= 7.5

    slop = {k: 8.5 for k in DIMENSIONS}
    slop_report = evaluate_design(slop, anti_slop_flags=["gratuitous-purple-gradient"])
    assert slop_report.passed is False

    low_a11y = {k: 8.5 for k in DIMENSIONS}
    low_a11y["accessibility"] = 6.0
    a11y_report = evaluate_design(low_a11y)
    assert a11y_report.passed is False
