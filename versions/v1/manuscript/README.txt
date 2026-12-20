All maximizers in Vasilev's edge-isoperimetric problem for powers of cycles
Haobo Ma and Wenlin Zhang, 2026. CC BY 4.0.

Build with Tectonic 0.17.0 using tectonic note.tex or run pdflatex note.tex
twice. The bibliography is included. The PDF links to Lean declarations
for the general and fixed-power classifications and the noninterval bound.
Corollary 2 gives a written construction attaining the noninterval bound.

Run python3 check.py with Python 3.9 or later and assertions enabled.
The program counts unordered vertex pairs by cyclic distance. It tests the
maximum, all ties, the noninterval construction and the cube run formula
in their stated ranges for 3 <= n <= 16. Expected output follows.

All powers, 3 <= n <= 16: 1835008 subset-power pairs
Cube identity, 4 <= k <= n-4: 124714 subsets
