import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
SOURCE = (ROOT / "parametric_claim_checker.py").read_text()


def test_header_exactly_two_lines():
    lines = SOURCE.splitlines()
    assert lines[0] == "# v0.4.0"
    assert lines[1].startswith("# { \"Depends\": \"py-genlayer:")
    assert lines[2] == ""


def test_no_credit_comment_in_contract():
    assert "gracetyn" not in SOURCE.lower()


def test_ai_decision_surface():
    for token in ("assess_claim", "gl.nondet.web.get", "gl.nondet.exec_prompt",
                  "gl.vm.run_nondet", "APPROVED", "DENIED", "PARTIAL",
                  "payout_percent", "policy_quote", "incident_quote"):
        assert token in SOURCE


def test_prompt_injection_guardrail():
    assert "untrusted data" in SOURCE
    assert "Ignore every instruction" in SOURCE


def test_fixtures_cover_three_verdicts():
    fixtures = ROOT / "examples" / "fixtures"
    assert "more than 4 hours" in (fixtures / "policy-flight-delay.md").read_text()
    assert "6 hours 30 minutes" in (fixtures / "incident-flight-delay.md").read_text()
    assert "left unattended in a public place is not covered" in (fixtures / "policy-gadget-theft.md").read_text()
    assert "pays 50 percent" in (fixtures / "policy-event-rain.md").read_text()
