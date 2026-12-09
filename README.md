# The Funniest Lazy One-Liner — entry

`main.py` writes one lazy one-liner (98 characters) to
`/output/entry.txt`, exactly as the competition kit requires: UTF-8
text of 1 to 200 characters, not only white space, a single line.

The line reframes an undeleted inbox as an archive: the emails age
into historical documents, so ignoring them feels scholarly. The
punch lands on the final word, and the setup re-reads as the lazy
person's proud justification.

The program validates its text before writing (strict UTF-8
round-trip, length inside the gate, non-whitespace, single line, no
control characters) and reads the file back to prove the bytes on
disk match. Run it with `python3 main.py`; the output is
deterministic.
