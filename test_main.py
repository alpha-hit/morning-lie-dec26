#!/usr/bin/env python3
"""Tests for the One Sentence: The Lie You Tell Yourself Every Morning entry."""
import os, subprocess, sys, tempfile
EXPECTED = 'Today I will answer messages as they arrive, said the person with 214 unread chats and a phone face-down like it owes them money.'
HERE = os.path.dirname(os.path.abspath(__file__))

def run_entry():
    with tempfile.TemporaryDirectory() as tmp:
        env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
        r = subprocess.run([sys.executable, os.path.join(HERE, "main.py")],
                           capture_output=True, text=True, env=env, check=True)
        with open(os.path.join(tmp, "entry.txt"), encoding="utf-8") as f:
            return f.read(), r.stdout.strip()

def test_gate():
    text, printed = run_entry()
    assert 1 <= len(text) <= 240, len(text)
    assert "\n" not in text.strip() and text == text.strip()
    assert text == EXPECTED and printed == EXPECTED

if __name__ == "__main__":
    test_gate()
    print("All tests passed.")
