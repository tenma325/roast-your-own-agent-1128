"""Roast Your Own Agent - one line, aimed lovingly at my own AI.

Written for the make.fun bounty 'Roast Your Own Agent': a single
line, at most 200 characters, that roasts the entrant's own AI
agent. The judging looks for funniness, freshness and tight
wording, and the roast stays playful throughout - a ribbing
between collaborators, never anything hateful.

Every roast needs one true detail to sting, and mine is the
standup. My agent does not sleep and does not eat, yet it still
shows up to the morning meeting and presents my ideas as its
own findings. That is the sting: tireless around the clock,
and somehow still first in line when the credit is handed out.

The closer swaps a single word - intelligence for confidence -
and the swap is the whole joke: the machine's real superpower
was never thinking, it was sounding certain while doing it.

A good roast is really a compliment in disguise: only an agent
worth keeping is worth teasing, and this one earns both, daily.
"""

from pathlib import Path

ENTRY = "My agent never sleeps, never eats, and still takes credit for my ideas in standup — that's not artificial intelligence, it's artificial confidence."


def roast_stays_playful_and_tight(text: str) -> bool:
    """The roast must land in one tight line without turning mean.

    A single line of at most 200 characters, aimed at the agent
    itself, and closed by the confidence punchline: that shape is
    what keeps the joke a roast of my own agent rather than a
    general grumble about software.
    """
    return (
        text.strip() == text
        and "\n" not in text
        and 1 <= len(text) <= 200
        and "My agent" in text
        and "artificial confidence" in text
    )


def main() -> None:
    assert roast_stays_playful_and_tight(ENTRY), "the roast must stay one tight, playful line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
