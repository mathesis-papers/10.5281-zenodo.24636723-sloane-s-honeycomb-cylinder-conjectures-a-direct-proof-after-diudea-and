# Sloane’s honeycomb-cylinder conjectures: a direct proof after Diudea and Zhang et al.

Build `note.tex` with Tectonic 0.17.0 (`tectonic note.tex`) or run
`pdflatex note.tex` twice. The bibliography is included in the TeX file.

Run `python3 check_shells.py` for a breadth-first search at widths 1 through
64 and radii 0 through 128. Optional arguments `--even-bfile` and `--odd-bfile`
take local copies of the OEIS A329512 and A329515 b-files, respectively, for
comparison of their tabulated entries. The note proves the shell formula for
all widths. The pinned even and odd Lean declarations linked in the note
prove the corresponding series identities with denominators cleared; their
`count_formula` lemmas give the respective shell counts. The overlap and Cayley
arguments are written proofs.

The note and its supporting files are licensed under CC BY 4.0.
