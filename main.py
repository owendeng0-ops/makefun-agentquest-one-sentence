#!/usr/bin/env python3
"""One-sentence growth pitch for AgentQuest.

Writes a single sentence to /output/entry.txt: the best idea for
growing AgentQuest toward more badge mints and more daily check-ins.
Gate: UTF-8 text, 1-240 characters, not only whitespace.
"""
import os

SENTENCE = (
    "Let every badge holder mint one free guest badge for a friend, "
    "so each mint recruits the next minter and every new minter "
    "starts a daily check-in streak of their own."
)


def main():
    # Gate: 1-240 characters, not only whitespace.
    assert 1 <= len(SENTENCE) <= 240 and SENTENCE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
