import logging
from collections import defaultdict

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

transactions = [
    {"id": 1, "user_id": 1, "amount_us_cents": 200000, "card_id": 1},
    {"id": 2, "user_id": 1, "amount_us_cents": 600000, "card_id": 1},
    {"id": 3, "user_id": 1, "amount_us_cents": 1100000, "card_id": 1},
    {"id": 4, "user_id": 2, "amount_us_cents": 100000, "card_id": 2},
    {"id": 5, "user_id": 2, "amount_us_cents": 100000, "card_id": 3},
    {"id": 6, "user_id": 2, "amount_us_cents": 100000, "card_id": 4}
]

LOW = "low"
MEDIUM = "medium"
HIGH = "high"


def _check_total_transaction_amount(transaction) -> str:
    logging.info(f"Checking transaction amount for transaction: {transaction}")
    risk = LOW
    if transaction["amount_us_cents"] > 1000000:
        risk = HIGH
    elif transaction["amount_us_cents"] > 500000:
        risk = MEDIUM
    logging.info(f"_check_total_transaction_amount returned: {risk}")
    return risk


def _check_user_total_spend(user_total_spend, user_id) -> str:
    logging.info(f"Checking user total spend for user {user_id}: {user_total_spend[user_id]}")
    risk = LOW
    if user_total_spend[user_id] > 2000000:
        risk = HIGH
    elif user_total_spend[user_id] > 1000000:
        risk = MEDIUM
    logging.info(f"_check_user_total_spend returned: {risk}")
    return risk


def _count_users_card(user_cards, user_id) -> str:
    logging.info(f"Counting user cards for user {user_id}: {user_cards[user_id]}")
    risk = LOW
    if len(user_cards[user_id]) > 2:
        risk = HIGH
    elif len(user_cards[user_id]) > 1:
        risk = MEDIUM
    logging.info(f"_count_users_card returned: {risk}")
    return risk


def check_risk(transactions: list) -> dict:
    logging.info(f"Checking risk for {len(transactions)} transactions.")
    risk_levels = []
    risk_order = {LOW: 0, MEDIUM: 1, HIGH: 2}

    user_total_spend = defaultdict(int)
    user_cards = defaultdict(set)

    for transaction in transactions:
        logging.info(f"Processing transaction: {transaction}")
        user_id = transaction["user_id"]
        user_total_spend[user_id] += transaction["amount_us_cents"]
        user_cards[user_id].add(transaction["card_id"])

        risk1 = _check_total_transaction_amount(transaction)
        risk2 = _check_user_total_spend(user_total_spend, user_id)
        risk3 = _count_users_card(user_cards, user_id)

        final_risk = LOW
        if risk_order[risk1] > risk_order[final_risk]:
            final_risk = risk1
        if risk_order[risk2] > risk_order[final_risk]:
            final_risk = risk2
        if risk_order[risk3] > risk_order[final_risk]:
            final_risk = risk3

        risk_levels.append(final_risk)
        logging.info(f"Final risk for transaction {transaction.get('id')} is {final_risk}")

    result = {"risk_ratings": risk_levels}
    logging.info(f"Finished checking risks. Result: {result}")
    return result


print(check_risk(transactions))
