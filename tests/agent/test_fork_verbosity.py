"""Only the uncovered Chat Completions wire field is fork-owned."""

from types import SimpleNamespace

import pytest

from agent.transports.chat_completions import _finish_kwargs


@pytest.mark.parametrize("verbosity", ["low", "medium", "high"])
def test_gpt_chat_completions_sends_real_verbosity_field(verbosity):
    result = _finish_kwargs({"model": "gpt-5.6"}, [], {"text_verbosity": verbosity}, SimpleNamespace(prompt_cache_key=False, unsupported_params=()))
    assert result["verbosity"] == verbosity
    assert "text_verbosity" not in result and "text" not in result


@pytest.mark.parametrize("model,verbosity", [("claude-sonnet", "high"), ("gpt-5.6-codex", "low"), ("gpt-5.6", None), ("gpt-5.6", "invalid")])
def test_unrelated_or_unconfigured_requests_do_not_gain_field(model, verbosity):
    result = _finish_kwargs({"model": model}, [], {"text_verbosity": verbosity}, SimpleNamespace(prompt_cache_key=False, unsupported_params=()))
    assert "verbosity" not in result

def test_astra_63_codex_efforts():
    from agent.reasoning_effort import codex_supported_efforts
    for slug in ("gpt-6.3-astra", "openai-codex/gpt-6.3-astra-900k"):
        assert codex_supported_efforts(slug) == ("low", "medium", "high", "xhigh", "max")
