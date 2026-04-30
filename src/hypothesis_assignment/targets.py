from __future__ import annotations

from dataclasses import dataclass, field
from typing import Iterable


def reverse_twice(values: list[int]) -> list[int]:
    """Return a list after applying reverse twice."""
    return list(reversed(list(reversed(values))))


def normalize_tags(tags: Iterable[str]) -> list[str]:
    """Normalize user-provided tags.

    Rules:
    - remove leading and trailing whitespace;
    - lowercase every tag;
    - remove empty tags;
    - remove duplicates;
    - return tags in sorted order.
    """
    result: set[str] = set()

    for tag in tags:
        normalized = tag.strip().lower()
        if normalized:
            result.add(normalized)

    return sorted(result)


@dataclass
class BankAccount:
    """A deliberately small class for stateful testing practice."""

    _balance: int = 0
    _transactions: list[tuple[str, int]] = field(default_factory=list)

    @property
    def balance(self) -> int:
        return self._balance

    @property
    def transactions(self) -> list[tuple[str, int]]:
        return list(self._transactions)

    def deposit(self, amount: int) -> None:
        if amount <= 0:
            raise ValueError("deposit amount must be positive")

        self._balance += amount
        self._transactions.append(("deposit", amount))

    def withdraw(self, amount: int) -> bool:
        if amount <= 0:
            raise ValueError("withdraw amount must be positive")

        if amount > self._balance:
            self._transactions.append(("failed_withdraw", amount))
            return False

        self._balance -= amount
        self._transactions.append(("withdraw", amount))
        return True

    def reset(self) -> None:
        self._balance = 0
        self._transactions.clear()
