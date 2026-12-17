# Simulations and Symbolic Verification

This directory contains reproducible symbolic derivations and is reserved for numerical experiments supporting the TDTM project.

## Available Scripts

- `verify_tdtm_math.py`: Uses `sympy` to independently verify the 5D metric determinant, Christoffel symbols, Ricci tensor/scalar, Euler–Lagrange equations, conjugate momentum $p_u$, and scalar-field dispersion relation.

### Running Symbolic Verification

```bash
pip install sympy
python simulations/verify_tdtm_math.py
```

> **Note:** Symbolic or numerical verification checks algebraic consistency; it does not constitute a physical proof of the framework.
