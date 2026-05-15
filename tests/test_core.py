from signalguard.core import evaluate_signal


def test_act_when_all_signals_are_strong():
    result = evaluate_signal(0.91, 0.88, 0.86, "clean setup")
    assert result.decision == "ACT"
    assert result.confidence == 0.86
    assert result.size_fraction == 0.35


def test_wait_when_signal_is_moderate():
    result = evaluate_signal(0.80, 0.78, 0.76)
    assert result.decision == "WAIT"
    assert result.size_fraction == 0.10


def test_skip_when_risk_is_low():
    result = evaluate_signal(0.94, 0.91, 0.55)
    assert result.decision == "SKIP"
    assert result.size_fraction == 0.0


def test_skip_when_signals_conflict():
    result = evaluate_signal(0.95, 0.92, 0.60)
    assert result.decision == "SKIP"
    assert "conflict" in result.reason.lower()
