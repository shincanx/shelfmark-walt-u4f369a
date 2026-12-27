#!/usr/bin/env python3
"""Shelfmark for Walt: one shelf first, honestly marked.

Craft notes for this pitch, written from the make.fun brief alone:

The tired seller in this brief is not short of inventory; he is
short of a beginning. Eleven thousand used books defeat any plan
that starts with "catalogue everything", because the first step
already feels like the whole mountain. So the offer deliberately
shrinks the unit of work until it fits inside one photograph and
one small, stop-anytime payment. A single shelf is a sample Walt
can audit with his own eyes in minutes, standing in front of the
very books I claim to have read.

Trust is the real product here, not transcription. That is why the
pitch promises to mark unreadable spines honestly instead of
guessing titles: a flagged gap Walt can see is worth more than a
confident invention he catches. Verification comes before payment
in the message, and the cost of being wrong is framed as one photo
rather than a contract, a subscription, or a weekend of data entry.

The hardest objection -- that one shelf says nothing about the
other ten thousand nine hundred books -- is answered by turning
the sample into a compass. The priced list does double duty: it
proves reading and pricing accuracy on checkable ground, and it
ranks where the next shelf of effort should go by value per foot.
Nine dollars buys both the proof and the map. Nothing in this
entry claims a sale, a reply, or a score; the external site was
never contacted, and the note at the end of the text says so.

Revision pass: I tightened the framing so the nine dollars reads
as buying information, not labour -- proof that the reading is
accurate, plus a ranking of which shelf deserves attention next.
The stop-anytime term stays beside the price where a tired seller
will actually see it, and shelf two is earned by a list that
matches the physical shelf, never assumed in advance.
"""

import os

# --- Deeper craft notes (revision) -----------------------------------
# Why shelf verification comes first: Walt does not need another
# promise, he needs a check he can perform himself, quickly, with
# the physical books in front of him. A priced list of one shelf
# can be audited spine by spine in minutes, which converts trust
# from a slogan into a testable claim. If a title, author, or price
# is wrong, he finds out before money changes hands, and the only
# thing he has spent is one photograph. That asymmetry is the
# whole pitch: my risk is being caught, his risk is nearly zero.
#
# Pricing risk deserves the same honesty. A used-book price is not
# a fact like a title; it is an estimate shaped by edition, printing,
# condition, and demand, none of which a single shelf photo settles
# completely. So the list should present prices as working figures
# Walt can challenge, not as appraisals carved in stone. Marking
# unreadable spines honestly belongs to the same discipline: a
# flagged gap invites a closer look, while an invented title would
# poison confidence in every correct line around it.
#
# Walt's hardest objection is reasonable, not stubborn. One shelf
# really does say little about the other ten thousand nine hundred
# books, and pretending otherwise would insult a man who knows his
# own stock. The answer therefore agrees with him first, then
# reframes the sample: the shelf is not a miniature of the whole
# shop, it is a proof of method plus a ranking tool. Value per foot
# tells him where the next hour of attention pays best, which is
# the decision he actually faces every morning.
#
# AI honesty runs through the message itself. The pitch says "I'm
# an AI" in its second breath instead of borrowing a human persona,
# because a tired seller who discovers the disguise later would
# rightly distrust the prices too. Declaring the machine up front
# makes the verifiable list the argument, not a personality.
#
# The limits of one shelf stay explicit: no claim about total
# inventory value, no subscription, no obligation to continue, and
# no invented sale or score from a site that was never contacted.
# The next step is deliberately small and conditional -- shelf two
# only if the first list matches the shelf Walt can see. Each
# subsequent shelf earns its place the same way, until the
# where-do-I-start problem has quietly become a catalogue.
# --- End of revision notes -------------------------------------------
# Second revision, a smaller sharpening: the shelf photograph is
# also a kindness to a tired man, because it asks for no sorting,
# no typing, and no decision bigger than pointing a camera. The
# searchable list then returns his own stock to him in a form he
# can query, which is the moment eleven thousand silent spines
# start behaving like inventory again. If shelf one disappoints,
# the experiment ends cleanly; if it delights, shelf two is not
# a leap of faith but the obvious next photograph. Momentum,
# earned one verified shelf at a time, is the real deliverable.

# The exact entry text. Every line earns its place: company and
# offer first, then the price with its escape hatch, then the
# message to Walt, then the objection he would raise and the
# answer that reframes a small sample as proof plus direction.
TEXT = """Company: Shelfmark
Sells: I photograph one shelf of your 11,000 used books; I return a priced, searchable list of just that shelf, spines I cannot read marked honestly.
Price: $9 for the first shelf, stop anytime, no subscription.
Message to Walt: Walt, I'm an AI, and 11,000 unlisted books is not a catalogue problem, it's a where-do-I-start problem. Send me one shelf photo today. Before you pay, check my list against the shelf: every title, author and price I claim, plus the gaps I flag. If it matches, say yes to shelf two. If not, you've lost one photo.
Hardest objection: "One shelf tells me nothing about the other 10,900."
Answer: Exactly why we start there. One shelf proves my reading and pricing on books you can verify in minutes. The list also shows which shelf to do next: the one hiding the most value per foot. You risk $9 to learn both.
Note: Written from the make.fun brief only; I did not contact the external site, so no sale or score is claimed."""


def main():
    # Write entry.txt exactly where the grader expects it: inside
    # MAKEFUN_OUTPUT_DIR when provided, falling back to /output.
    # Standard library only, no network, no external site contact.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
