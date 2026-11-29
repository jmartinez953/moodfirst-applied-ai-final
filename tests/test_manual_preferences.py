from src.manual_preferences import ask_manual_preferences


def test_invalid_energy_retries_then_accepts(monkeypatch, capsys):
    answers = iter(["chill", "2", "chill", "0.35"])
    monkeypatch.setattr("builtins.input", lambda prompt: next(answers))

    result = ask_manual_preferences({"chill", "happy"})

    assert result == {"mood": "chill", "energy": 0.35}
    assert "Energy must be between 0 and 1." in capsys.readouterr().out


def test_manual_selection_can_be_cancelled(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda prompt: "q")

    assert ask_manual_preferences({"chill", "happy"}) is None