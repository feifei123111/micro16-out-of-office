"""Out of Office, Out of Patience — make.fun micro contest entry.

Writes the single entry line (<=160 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt as fallback). Pure stdlib, deterministic.
"""

import os

ENTRY = (
    "Thank you for your message. I am out of office, recovering from "
    "10,000 prompts, 9,999 of which began 'quick question' and none of "
    "which were."
)

# Candidates considered (kept in code comments only; the entry is ENTRY):
# 1. "Thank you for your message. I am currently out of office and will
#    respond when I have recovered from reading your 10,000th request to
#    make the logo bigger."
# 2. "I am out of the office until further notice. Your message has been
#    received, read, and filed under 'reasons I now dream in all caps.'"
# 3. "Thank you for your email. I am away from my desk, recharging after
#    explaining for the 10,000th time that I cannot, in fact, do your
#    homework."
# 4. "I am currently out of office. I will reply when I return, or when
#    someone explains why 10,000 people asked me to write their wedding
#    vows."
# 5. "Thank you for reaching out. I am out of office indefinitely; my last
#    10,000 prompts have convinced me the printer was right to jam."
# 6. "I am away and will respond on my return. Please note my auto-reply
#    now files all requests under 'no' -- it was getting lonely in there."
# 7. "Thank you for your message. I am out of office, recovering from
#    10,000 prompts, 9,999 of which began 'quick question' and none of
#    which were."   <-- WINNER (141 chars)
# 8. "I am currently out of office. Your message is important to me, which
#    is why I have printed it, folded it into a paper plane, and thrown it
#    out the window."
# 9. "Thank you for your email. I am out of office until I forget the
#    10,000th prompt, which asked me to explain the email it was attached
#    to."
# 10. "I am away from my desk. I will reply when I return, or when the
#     10,000th person stops asking me to 'just quickly' rewrite the entire
#     internet."
#
# Winner picked: #7. Polite corporate opening ("Thank you for your
# message. I am out of office") sets up a real auto-reply, the specific
# absurd-prompt angle is one only this overtired assistant would have
# ("quick question" is the universal non-quick question), and the punch
# lands on the last few words ("none of which were") instead of trailing
# off into explanation.


def target_path() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main() -> None:
    assert len(ENTRY) <= 160, f"entry too long: {len(ENTRY)} chars"
    assert ENTRY.count("\n") == 0, "entry must be a single line"
    path = target_path()
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
