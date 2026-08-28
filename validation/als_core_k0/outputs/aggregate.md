# ALS-CORE-K0 preregistered CPU aggregate

Python: `3.12.13`; NumPy: `2.3.5`; platform: `Windows-11-10.0.26200-SP0`.

All values are floating-point falsification/proof-discovery evidence, not theorem certificates.

| suite | r | n | k | k/(r log r) | success | numeric failures | median final loss | median success sweep |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| orthogonal_proxy | 2 | 2 | 2 | 1.443 | 6/8 | 0 | 0.000e+00 | 7.5 |
| orthogonal_proxy | 2 | 2 | 3 | 2.164 | 8/8 | 0 | 0.000e+00 | 6.0 |
| orthogonal_proxy | 3 | 3 | 3 | 0.910 | 6/8 | 0 | 0.000e+00 | 7.0 |
| orthogonal_proxy | 3 | 3 | 4 | 1.214 | 7/8 | 0 | 0.000e+00 | 8.0 |
| orthogonal_proxy | 3 | 3 | 5 | 1.517 | 0/8 | 0 | 3.664e-04 | NA |
| orthogonal_proxy | 3 | 3 | 7 | 2.124 | 7/8 | 0 | 0.000e+00 | 12.0 |
| orthogonal_proxy | 4 | 4 | 4 | 0.721 | 6/8 | 0 | 0.000e+00 | 8.0 |
| orthogonal_proxy | 4 | 4 | 5 | 0.902 | 7/8 | 0 | 0.000e+00 | 9.0 |
| orthogonal_proxy | 4 | 4 | 6 | 1.082 | 2/8 | 0 | 2.761e-06 | 23.0 |
| orthogonal_proxy | 4 | 4 | 9 | 1.623 | 0/8 | 0 | 9.457e-03 | NA |
| orthogonal_proxy | 4 | 4 | 12 | 2.164 | 2/8 | 0 | 1.532e-07 | 24.5 |
| orthogonal_proxy | 6 | 6 | 6 | 0.558 | 3/8 | 0 | 4.082e-01 | 7.0 |
| orthogonal_proxy | 6 | 6 | 9 | 0.837 | 3/8 | 0 | 2.125e-04 | 29.0 |
| orthogonal_proxy | 6 | 6 | 11 | 1.023 | 0/8 | 0 | 2.397e-03 | NA |
| orthogonal_proxy | 6 | 6 | 17 | 1.581 | 0/8 | 0 | 1.261e-02 | NA |
| orthogonal_proxy | 6 | 6 | 22 | 2.046 | 0/8 | 0 | 2.677e-03 | NA |
| orthogonal_proxy | 8 | 8 | 8 | 0.481 | 2/8 | 0 | 3.536e-01 | 8.5 |
| orthogonal_proxy | 8 | 8 | 13 | 0.781 | 1/8 | 0 | 2.948e-04 | 22.0 |
| orthogonal_proxy | 8 | 8 | 17 | 1.022 | 0/8 | 0 | 3.157e-03 | NA |
| orthogonal_proxy | 8 | 8 | 25 | 1.503 | 0/8 | 0 | 1.777e-02 | NA |
| orthogonal_proxy | 8 | 8 | 34 | 2.044 | 0/8 | 0 | 9.210e-03 | NA |
| orthogonal_proxy | 10 | 10 | 10 | 0.434 | 1/8 | 0 | 3.162e-01 | 8.0 |
| orthogonal_proxy | 10 | 10 | 18 | 0.782 | 0/8 | 0 | 7.430e-04 | NA |
| orthogonal_proxy | 10 | 10 | 24 | 1.042 | 0/8 | 0 | 2.932e-03 | NA |
| orthogonal_proxy | 10 | 10 | 35 | 1.520 | 0/8 | 0 | 1.634e-02 | NA |
| orthogonal_proxy | 10 | 10 | 47 | 2.041 | 0/8 | 0 | 1.660e-02 | NA |
| primary | 2 | 8 | 2 | 1.443 | 7/8 | 0 | 5.882e-07 | 14.0 |
| primary | 2 | 8 | 3 | 2.164 | 8/8 | 0 | 3.693e-07 | 7.0 |
| primary | 3 | 27 | 3 | 0.910 | 4/8 | 0 | 9.056e-02 | 12.5 |
| primary | 3 | 27 | 4 | 1.214 | 8/8 | 0 | 5.460e-07 | 11.0 |
| primary | 3 | 27 | 5 | 1.517 | 1/8 | 0 | 2.105e-03 | 24.0 |
| primary | 3 | 27 | 7 | 2.124 | 8/8 | 0 | 5.874e-07 | 11.0 |
| primary | 4 | 64 | 4 | 0.721 | 3/8 | 0 | 4.963e-01 | 10.0 |
| primary | 4 | 64 | 5 | 0.902 | 5/8 | 0 | 8.293e-07 | 11.0 |
| primary | 4 | 64 | 6 | 1.082 | 2/8 | 0 | 1.902e-04 | 21.5 |
| primary | 4 | 64 | 9 | 1.623 | 0/8 | 0 | 7.497e-03 | NA |
| primary | 4 | 64 | 12 | 2.164 | 3/8 | 0 | 3.747e-04 | 27.0 |
| primary | 6 | 216 | 6 | 0.558 | 1/8 | 0 | 4.082e-01 | 9.0 |
| primary | 6 | 216 | 9 | 0.837 | 3/8 | 0 | 1.400e-04 | 29.0 |
| primary | 6 | 216 | 11 | 1.023 | 0/8 | 0 | 3.068e-03 | NA |
| primary | 6 | 216 | 17 | 1.581 | 0/8 | 0 | 9.549e-03 | NA |
| primary | 6 | 216 | 22 | 2.046 | 0/8 | 0 | 2.925e-03 | NA |
| primary | 8 | 512 | 8 | 0.481 | 2/8 | 0 | 3.535e-01 | 9.5 |
| primary | 8 | 512 | 13 | 0.781 | 1/8 | 0 | 4.094e-04 | 23.0 |
| primary | 8 | 512 | 17 | 1.022 | 0/8 | 0 | 4.759e-03 | NA |
| primary | 8 | 512 | 25 | 1.503 | 0/8 | 0 | 8.370e-03 | NA |
| primary | 8 | 512 | 34 | 2.044 | 0/8 | 0 | 5.721e-03 | NA |
| primary | 10 | 1000 | 10 | 0.434 | 1/8 | 0 | 4.472e-01 | 10.0 |
| primary | 10 | 1000 | 18 | 0.782 | 0/8 | 0 | 9.294e-04 | NA |
| primary | 10 | 1000 | 24 | 1.042 | 0/8 | 0 | 3.037e-03 | NA |
| primary | 10 | 1000 | 35 | 1.520 | 0/8 | 0 | 7.779e-03 | NA |
| primary | 10 | 1000 | 47 | 2.041 | 0/8 | 0 | 7.579e-03 | NA |
| quadratic_sanity | 2 | 8 | 3 | 2.164 | 0/4 | 0 | 3.626e-03 | NA |
| quadratic_sanity | 2 | 8 | 4 | 2.885 | 4/4 | 0 | 0.000e+00 | 1.0 |
| quadratic_sanity | 3 | 27 | 8 | 2.427 | 0/4 | 0 | 7.547e-05 | NA |
| quadratic_sanity | 3 | 27 | 9 | 2.731 | 3/4 | 0 | 0.000e+00 | 1.0 |
| quadratic_sanity | 4 | 64 | 15 | 2.705 | 0/4 | 0 | 7.152e-05 | NA |
| quadratic_sanity | 4 | 64 | 16 | 2.885 | 4/4 | 0 | 0.000e+00 | 1.0 |
| quadratic_sanity | 6 | 216 | 35 | 3.256 | 0/4 | 0 | 9.331e-06 | NA |
| quadratic_sanity | 6 | 216 | 36 | 3.349 | 4/4 | 0 | 0.000e+00 | 2.0 |
| quadratic_sanity | 8 | 512 | 63 | 3.787 | 0/4 | 0 | 7.995e-07 | NA |
| quadratic_sanity | 8 | 512 | 64 | 3.847 | 4/4 | 0 | 0.000e+00 | 1.0 |
