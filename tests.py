
import unittest
from collections import defaultdict
from risk_checker import (
    _check_total_transaction_amount,
    _check_user_total_spend,
    _count_users_card,
    check_risk,
    LOW,
    MEDIUM,
    HIGH,
)

class TestRiskChecker(unittest.TestCase):

    def test_check_total_transaction_amount(self):
        """Tests risk based on a single transaction amount."""
        self.assertEqual(_check_total_transaction_amount({"amount_us_cents": 500000}), LOW)
        self.assertEqual(_check_total_transaction_amount({"amount_us_cents": 500001}), MEDIUM)
        self.assertEqual(_check_total_transaction_amount({"amount_us_cents": 1000000}), MEDIUM)
        self.assertEqual(_check_total_transaction_amount({"amount_us_cents": 1000001}), HIGH)

    def test_check_user_total_spend(self):
        """Tests risk based on cumulative user spend."""
        user_spend = defaultdict(int)
        user_spend[1] = 1000000
        user_spend[2] = 1000001
        user_spend[3] = 2000000
        user_spend[4] = 2000001

        self.assertEqual(_check_user_total_spend(user_spend, 1), LOW)
        self.assertEqual(_check_user_total_spend(user_spend, 2), MEDIUM)
        self.assertEqual(_check_user_total_spend(user_spend, 3), MEDIUM)
        self.assertEqual(_check_user_total_spend(user_spend, 4), HIGH)

    def test_count_users_card(self):
        """Tests risk based on number of distinct cards used."""
        user_cards = defaultdict(set)
        user_cards[1].add(1)
        user_cards[2].update([1, 2])
        user_cards[3].update([1, 2, 3])

        self.assertEqual(_count_users_card(user_cards, 1), LOW)
        self.assertEqual(_count_users_card(user_cards, 2), MEDIUM)
        self.assertEqual(_count_users_card(user_cards, 3), HIGH)

    def test_check_risk_scenario(self):
        """
        Tests the end-to-end risk evaluation with a specific transaction scenario.
        """
        transactions = [
            {"id": 1, "user_id": 1, "amount_us_cents": 200000, "card_id": 1},
            {"id": 2, "user_id": 1, "amount_us_cents": 600000, "card_id": 1},
            {"id": 3, "user_id": 1, "amount_us_cents": 1100000, "card_id": 1},
            {"id": 4, "user_id": 2, "amount_us_cents": 100000, "card_id": 2},
            {"id": 5, "user_id": 2, "amount_us_cents": 100000, "card_id": 3},
            {"id": 6, "user_id": 2, "amount_us_cents": 100000, "card_id": 4},
        ]
        
        expected_result = {
            "risk_ratings": [
                "low",
                "medium",
                "high",
                "low",
                "medium",
                "high"
            ]
        }
        
        actual_result = check_risk(transactions)
        self.assertEqual(actual_result, expected_result)

if __name__ == '__main__':
    unittest.main()
