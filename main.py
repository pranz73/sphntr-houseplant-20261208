#!/usr/bin/env python3
"""Your houseplant's one-line review of you.

Judging order: (1) plant voice, (2) comic timing, (3) originality,
(4) word economy. One line, at most 199 characters, written to
/output/entry.txt.

Candidates drafted and scored:
  A. "Performance review: watering inconsistent, lighting theoretical,
      morale - I have dropped three leaves and consider this my
      resignation letter."
      Voice: strong (leaves as resignation). Timing: good end punch.
      Originality: good. Economy: "morale" is vague; the resignation
      metaphor needs explaining.
  B. "Exceeds expectations at apologizing to me; meets none for water.
      I am not dead, merely conducting a slow, leaf-by-leaf protest."
      Voice: strong. Timing: solid semicolon turn. Originality: the
      protest is nice but "leaf-by-leaf" slows the landing.
  C. "Q4 feedback: you rotate me toward light you then block with
      laundry. Development area: everything. Overall rating:
      photosynthesizing out of spite."
      Voice: good and specific. Timing: three beats, slightly busy.
      Economy: laundry detail is funny but steals space from watering.
  D. "Manager notes: hydration delivered in panic floods after
      droughts; praise: excellent at buying more of us. I would like
      to transfer departments (window)."
      Voice: good. Timing: window punch lands. Originality: transfer
      joke is fresh. Economy: "Manager notes" is weaker HR framing
      than a formal review header.
  E. "Annual review: attendance by caretaker sporadic; sunlight
      adequate when curtains remembered; I have survived, which we
      both keep calling a success."
      Voice: quieter, sadder. Timing: gentle. Economy: fine, but the
      ending explains the joke instead of snapping it shut.

Winner before revision: a blend of D's panic-flood watering, E's
curtains, and C's spite ending, under a formal review header so the
cold HR language collides with a creature that can only sit and wilt.

Partial revision (timing + economy): the spite ending projected a
human emotion and explained itself. Replaced it with the plant's
only available HR channel - "Feedback submitted: three dropped
leaves." The colon delays the reveal to the final three words, the
voice becomes unmistakably a plant's, and the line sheds words.
"""

import os

LINE = (
    "Performance review: watering in panic floods after droughts, "
    "light subject to curtains, neglect exceeds expectations. "
    "Feedback submitted: three dropped leaves."
)


def main() -> None:
    assert "\n" not in LINE
    assert len(LINE) <= 199, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
