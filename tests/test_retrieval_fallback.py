from src import check_retrieval


def test_explanation_failure_uses_scoring_fallback(monkeypatch, capsys):
    def fake_parse(request, allowed_moods):
        return {"mood": "chill", "energy": 0.35}

    def failed_generation(preferences, recommendations):
        raise RuntimeError("Simulated service failure.")

    monkeypatch.setattr(check_retrieval, "parse_preferences", fake_parse)
    monkeypatch.setattr(check_retrieval, "generate_explanations", failed_generation)

    check_retrieval.main()

    output = capsys.readouterr().out
    assert "Rule-based fallback" in output
    assert "1. Library Rain" in output
    assert "Explanation: Mood match: chill (+70.00)" in output
    assert "Simulated service failure." not in output


def test_parser_failure_uses_manual_preferences(monkeypatch, capsys):
    def failed_parse(request, allowed_moods):
        raise RuntimeError("Simulated parser failure.")

    def failed_generation(preferences, recommendations):
        raise RuntimeError("Simulated explanation failure.")

    answers = iter(["chill", "0.35"])
    monkeypatch.setattr("builtins.input", lambda prompt: next(answers))
    monkeypatch.setattr(check_retrieval, "parse_preferences", failed_parse)
    monkeypatch.setattr(check_retrieval, "generate_explanations", failed_generation)

    check_retrieval.main()

    output = capsys.readouterr().out
    assert "Preference source: Manual selection" in output
    assert "Rule-based fallback" in output
    assert "1. Library Rain" in output
    assert "Simulated parser failure." not in output
    assert "Simulated explanation failure." not in output