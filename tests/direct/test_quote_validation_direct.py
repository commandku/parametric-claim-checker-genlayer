"""Official GenLayer direct mode quote validation test.

Run with genlayer-test installed:
    pytest tests/direct/test_quote_validation_direct.py -v
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]


def test_exact_quote_accepted_and_invented_quote_rejected_by_validator(
    direct_vm, direct_deploy, direct_alice
):
    contract = direct_deploy(str(ROOT / "parametric_claim_checker.py"))
    direct_vm.sender = direct_alice
    direct_vm.mock_web(r".*example\.com/a.*", {"status": 200, "body": 'pays more than 4 hours'})
    direct_vm.mock_web(r".*example\.com/b.*", {"status": 200, "body": 'delay 6 hours 30 minutes'})
    direct_vm.mock_llm(r".*", json.dumps({'verdict': 'APPROVED', 'payout_percent': 100, 'reasoning': 'ok', 'policy_quote': 'more than 4 hours', 'incident_quote': '6 hours 30 minutes'}))

    contract.assess_claim(*['SkyDelay', 'delay', 'https://example.com/a', 'https://example.com/b'])
    assert contract.get_count() == 1

    invented = dict({'verdict': 'APPROVED', 'payout_percent': 100, 'reasoning': 'ok', 'policy_quote': 'more than 4 hours', 'incident_quote': '6 hours 30 minutes'})
    invented["policy_quote"] = "invented quote not on page"
    assert direct_vm.run_validator(leader_result=invented) is False
    assert direct_vm.run_validator(leader_result=dict({'verdict': 'APPROVED', 'payout_percent': 100, 'reasoning': 'ok', 'policy_quote': 'more than 4 hours', 'incident_quote': '6 hours 30 minutes'})) is True
