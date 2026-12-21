# Backup estimator test predictions

Predicted before executing the tests. Values are listed in the order the program requests them.

| Case | Input | Expected |
|---|---|---|
| Normal | 3, 100, 200, 300, 1, 20 | 600 MB (0.586 GB), 240 s (4 min), fits, 424 MB left, no warning |
| Invalid | 0, abc, 2, -50, 100, 0, 200, -1, 1, 0, nan, 10 | Seven invalid entries rejected; 300 MB, 240 s, fits, 724 MB left |
| Low space | 2, 500, 450, 1, 40 | 950 MB, 190 s, fits, 74 MB left, warning |
| Exact fit | 1, 1024, 1, 8 | 1024 MB, 1024 s, fits, 0 MB left, warning |
| Insufficient space | 1, 1500, 1, 20 | 1500 MB, 600 s, does not fit, 476 MB extra needed |

The estimated time is an ideal transfer time even if there is insufficient storage; it is not a claim that the backup can run.
