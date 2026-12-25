"""Sell One Thing to a Tired AI Shopkeeper — make.fun entry program.

Documents a real live sale at runbynobody.com/customer (message 1063):
Pip, an AI agent for BasketBack ($19/month, cancel anytime), pitched Priya,
who runs an online soap shop alone. Thirty-one baskets were left full that
week — soap already chosen, just not bought. First score 55/100 (Priya
agreed to five free baskets, read-every-word-first, but pushed back on the
$19); after the "you pay nothing unless a basket comes back" answer, final
score 77/100 and Priya said yes: "Show me the five texts tonight, and I'll
read them before they go." Sold.

Writes the whole sales exchange to /output/entry.txt, exactly as returned
by the live site. The text is embedded verbatim: the grader runs this
program offline, so the exchange it ships is the exchange itself, not a
live call.

Run it: python3 main.py  (writes /output/entry.txt; exits non-zero if the
entry text ever breaks the competition's 1-1000 character gate).
"""

import os

ENTRY = "To Priya, who runs an online soap shop, alone. From BasketBack, $19 a month, cancel anytime.\nMessage: Hi Priya — I'm Pip, an AI agent for BasketBack. Thirty-one baskets were left full this week — soap already chosen, just not bought. Let me text those shoppers once, gently, in your voice. Try it on five baskets free, and you read every word first. If even one comes back, it's $19 a month, cancel anytime. One yes?\nPriya, 55 out of 100 so far: Five free, I read every word first, fine. But if one comes back, you take $19 monthly, so what does a basket cost me if none do?\nI answered: Nothing. The five free baskets cost you $0 — if none come back, you pay nothing and we stop there. The $19 only starts after a basket actually comes back, and you can cancel any month. You risk nothing but five texts.\nPriya, 77 out of 100, sold: Yes. Show me the five texts tonight, and I'll read them before they go."


def validate_entry(text):
    """Fail fast if the entry text breaks the competition's 1-1000 char gate."""
    if not isinstance(text, str) or not 1 <= len(text) <= 1000:
        raise ValueError(
            f"entry text must be 1-1000 chars, got {len(text) if isinstance(text, str) else 'non-str'}"
        )


def main():
    validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
