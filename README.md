# Challenge

## Description

You are given a list of transactions. Your task is to **implement a function** that evaluates each transaction and assigns it a risk level: `"low"`, `"medium"`, or `"high"`.

A transaction may satisfy multiple risk conditions; in such cases, your function must return the **highest applicable risk level**.

**Risk Rules:**

| **Condition** | **Risk** |
| --- | --- |
| Transaction amount > $5000 | `medium` |
| Transaction amount > $10000 | `high` |
| User’s total spend > $10000 | `medium` |
| User’s total spend > $20000 | `high` |
| User uses more than 1 card | `medium` |
| User uses more than 2 cards | `high` |

### Input

- `transactions` (array): A list of transactions.
- Each transaction has the following fields:
    - `id` (int): Unique identifier for the transaction
    - `user_id` (int): Identifier of the user performing the transaction
    - `amount_us_cents` (int): Amount of the transaction in cents (USD)
    - `card_id` (int): Identifier of the card used

**Example Input (JSON):**

```json
{
  "transactions": [
    {"id": 1, "user_id": 1, "amount_us_cents": 200000, "card_id": 1},
    {"id": 2, "user_id": 1, "amount_us_cents": 600000, "card_id": 1},
    {"id": 3, "user_id": 1, "amount_us_cents": 1100000, "card_id": 1},
    {"id": 4, "user_id": 2, "amount_us_cents": 100000, "card_id": 2},
    {"id": 5, "user_id": 2, "amount_us_cents": 100000, "card_id": 3},
    {"id": 6, "user_id": 2, "amount_us_cents": 100000, "card_id": 4}
  ]
}
```

### Output

- Return a list of strings, where the **nth** string is the risk level (`"low"`, `"medium"`, or `"high"`) of the **nth** transaction.

**Example Output (JSON):**

```json
{
  "risk_ratings": [
    "low",
    "medium",
    "high",
    "low",
    "medium",
    "high"
  ]
}
```




# Final challenge summary:
Bug:
- _check_user_total_spend and _count_users_card look at all transactions for the user (past + future)

Fix:
- Added user_total_spend and user_cards as state dictionaries updated incrementally in the loop
- _check_user_total_spend and _count_users_card now take those state dicts instead of scanning all transactions
