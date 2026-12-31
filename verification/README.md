# Reproduce the finite calculation

Two nonorthogonal one-photon modes give incompatible rank-one projections. The finite calculation checks the span bound on this shell and evaluates displaced thermal photon tails by Gaussian quadrature of the Poisson mixture. These finite probabilities illustrate threshold broadening. They are neither optimal finite-sample scores nor a simulation of the full receiver.

Use Python 3.11 or later with assertions enabled. Run from the root of this repository.

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/check.py
```

Expected output, allowing for rounding in final digits

```text
25 0.03868 0.47677 0.88341
100 0.06377 0.50407 0.90845
400 0.07263 0.50514 0.9158
```

[Calculation](check.py) · [Assumptions and analytical proofs](../science/README.md)
