from hypothesis import settings
from hypothesis import strategies as st
from hypothesis.stateful import RuleBasedStateMachine, invariant, rule, run_state_machine_as_test

from hypothesis_assignment.targets import BankAccount


# TODO: Replace this placeholder with a stateful Hypothesis test.
# Required idea:
# - create a RuleBasedStateMachine;
# - keep a simple model_balance integer;
# - define rules for deposit and withdraw;
# - define an invariant comparing BankAccount.balance with model_balance.
#
# Recommended final line after defining your machine:
#
# def test_bank_account_state_machine():
#     run_state_machine_as_test(
#         BankAccountMachine,
#         settings=settings(max_examples=25, stateful_step_count=20),
#     )
def test_bank_account_stateful_placeholder():
    raise NotImplementedError("Write a Hypothesis stateful test for BankAccount")
