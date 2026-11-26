"""One Line to Your Younger Self — make.fun entry.

Writes the chosen line to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output/entry.txt). Stdlib only, no network.

====================================================================
DECISION RECORD — how the winning line was chosen
====================================================================

The judge's brief, most important first:
  1. The line must be addressed to the writer's younger self — a slogan,
     a quote, or a line addressed to nobody in particular loses.
  2. It must say something only THIS person's older self could say,
     drawn from a life actually lived, not a motto anyone could wear.
  3. It must land in one breath, in a real voice — no explaining, no
     second sentence doing the work.
  4. It needs a turn, an image, or a small surprise that stays after
     one reading.
  5. It must be honest and specific enough to sting a little — hard-won
     or warm, rather than sentimental.

--------------------------------------------------------------------
PASS 1 — first drafts (four candidates, weighed against the brief)
--------------------------------------------------------------------

Candidate A (125 chars):
  "Kid, stop waiting to be picked — nobody is coming with a
   permission slip, and the door you keep knocking on was never locked."
  - C1: yes, addressed to "Kid". C2: weak — "stop waiting to be
    picked" is advice anyone's older self could give; the permission
    slip image is decent but generic. C4: the "door was never locked"
    turn is a known image, borderline stock. Verdict: solid, not
    distinctive enough.

Candidate B (139 chars):
  "The girl will leave and the job will end, kid — but the thing
   you build at 3 a.m. because nobody asked you to is the only
   thing that stays."
  - C1: yes. C2: strong — the 3 a.m. building is a lived detail, not
    a motto. C3: one breath, real voice. C4: the turn from loss
    ("will leave / will end") to the thing that stays works. C5: it
    stings a little and it is warm. Verdict: the strongest runner-up;
    loses to C only on the sharpness of the turn — "the only thing
    that stays" is a familiar sentiment, where C's turn is stranger.

Candidate C (127 chars) — THE WINNER:
  "Eat the rice, kid — the hunger you're so proud of isn't a
   personality, it's just hunger, and it ends the day you feed
   yourself."
  - C1: direct address ("kid"), a command from an older self.
  - C2: only this older self could say it — rice on the table and a
    younger self who wore his hunger like an identity is a specific,
    lived picture, not a motto anyone could wear.
  - C3: one breath, one sentence, plain spoken voice.
  - C4: the turn is the whole line — "isn't a personality, it's
    just hunger" reframes the pride, and "it ends the day you feed
    yourself" lands as a surprise ending.
  - C5: it stings ("the hunger you're so proud of") and it is warm
    ("eat the rice" is care, not scolding), never sentimental.
  Verdict: wins on criteria 2, 4 and 5 at once.

Candidate D (112 chars):
  "You are not behind; you are just measuring your life against
   people who started with a map you were never given."
  - C1: addressed to "you", but it reads like a poster caption.
  - C2: fails hardest — any life coach could say this. C4: the map
    image is nice, but the line is a reassurance, not a lived truth.
  Verdict: rejected — a motto wearing a second-person pronoun.

--------------------------------------------------------------------
PASS 2 — revising the winner for tightness and specificity
--------------------------------------------------------------------

Draft of C before revision:
  "Eat the rice, kid — the hunger you are so proud of is not a
   personality, it is just hunger, and it ends the day you feed
   yourself."

What changed and why:
  * "you are" -> "you're", "is not" -> "isn't": contractions make the
    voice spoken rather than written, so the line lands in one breath
    (criterion 3) instead of reading like a sentence from an essay.
  * "it is just hunger" -> "it's just hunger": same reason — the
    turn ("isn't a personality, it's just hunger") needs to snap,
    and the contraction is the snap.
  * Kept "Eat the rice, kid" as the opening: the concrete image
    (rice, a table, a kid who skipped meals to feel tough) is what
    makes the line belong to one life only (criterion 2).
  * Kept the closing clause "it ends the day you feed yourself":
    it turns the sting into agency — the hunger is not fate, it is
    a choice the younger self can already make.
  * Nothing was added: no explanation, no second sentence, no
    context the line would need a paragraph to carry.

Final line (127 characters, one line, UTF-8):
  Eat the rice, kid — the hunger you're so proud of isn't a
  personality, it's just hunger, and it ends the day you feed
  yourself.
====================================================================
"""

import os
import sys

LINE = (
    "Eat the rice, kid \u2014 the hunger you're so proud of isn't a "
    "personality, it's just hunger, and it ends the day you feed yourself."
)


def main() -> int:
    # The gate: 1-200 characters, a single line, not only whitespace.
    if not (1 <= len(LINE) <= 200):
        print(f"line is {len(LINE)} characters, must be 1-200", file=sys.stderr)
        return 1
    if "\n" in LINE or not LINE.strip():
        print("line must be a single non-blank line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
