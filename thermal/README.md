# 1D thermal transient: heated wall slab

When does the back face of a heated wall cross a temperature limit?

## The model

Heat diffuses through a one-dimensional slab with constant properties. The hot
face at `x=0` takes a fixed heat flux `q''`. The back face at `x=L` is adiabatic.
An explicit FTCS scheme advances the solution, with the timestep held under the
stability limit `dx^2 / (2*alpha)`.

Full equations and limitations: [docs/model.md](docs/model.md).

## Run it

From the repo root:

```bash
streamlit run thermal/app.py
pytest thermal/tests -q
```

## What to try

The baseline case is steel-like: k 50 W/mK, 7,800 kg/m^3, cp 500 J/kgK, 10 mm
thick, 50 kW/m^2 applied, 400 K limit. It crosses the limit at 79.3 s on a
51-node grid, with dx 0.200 mm and dt 0.624 ms.

- **Raise the flux.** Time to limit drops roughly in proportion.
- **Thicken the wall.** The back face takes longer, since there is more mass to
  heat before the gradient reaches it.
- **Refine the grid.** The displayed timestep shrinks with `dx^2`, so doubling
  the node count roughly quadruples the step count.

## The adiabatic boundary

Both faces use ghost nodes. The back face is the interesting one, because the
shortcut most people reach for is subtly wrong. Setting the last node equal to
its neighbour each step looks like a zero gradient and produces a plausible
curve, but it adds heat the flux boundary never supplied. Over a 2 s baseline
run the slab holds 0.43% more energy than entered it, and the back face crosses
its limit about a second early.

Mirroring a ghost node about `x=L` instead conserves energy to within rounding.
`test_back_face_conserves_energy` compares stored energy against `q'' * t` and
fails if that regresses.

## Validation

`pytest thermal/tests -q` checks that higher flux heats the back face faster,
that a thicker wall delays the limit, that temperatures stay finite, and that
the energy balance closes. No comparison against measured data has been done.

## Next steps

A convective boundary at the hot face, temperature-dependent conductivity, and
driving the hot-face flux from a re-entry heat pulse rather than a constant.
