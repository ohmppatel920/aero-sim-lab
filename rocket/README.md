# Rocket trajectory simulator

Given a simple sounding-rocket model, how high and how far does it fly, and what
is the peak aerodynamic load?

## The model

Point mass in the vertical plane, carrying thrust, quadratic drag, and gravity.
Mass falls linearly through the burn. Air density follows an exponential
atmosphere. Thrust points along the launch angle until the vehicle passes a set
speed, then points along velocity, which approximates a gravity turn without
modelling attitude.

Full equations, assumptions, and limitations: [docs/model.md](docs/model.md).

Because the state is `[x, z, vx, vz, m]`, this is a planar 2-DOF translational
model. It is not a 3-DOF or 6-DOF simulation; there is no pitch state and no
aerodynamic moment.

## Run it

From the repo root, after `pip install -r requirements.txt`:

```bash
streamlit run rocket/app.py
pytest rocket/tests -q
```

## What to try

Default inputs give apogee 3,104 m, range 11,265 m, max-q 61.0 kPa, impact at
60.6 s.

- **Raise thrust.** 2.0 kN reaches 598 m, 2.6 kN reaches 3,104 m, 3.2 kN reaches
  6,655 m. The jump is steep because extra speed during the burn also deepens the
  gravity turn.
- **Raise Cd.** Watch max-q and apogee move in opposite directions.
- **Move the align-speed slider.** Low values turn the vehicle over almost
  immediately (189 m apogee at 5 m/s), high values hold it on the rail and keep
  the altitude (6,415 m at 400 m/s). This slider, not thrust, is the one that
  changes the shape of the trajectory most.

## Validation

`pytest rocket/tests -q` checks that ground impact only happens after apogee,
that final mass equals dry mass, and that raising thrust raises apogee. These
are trend checks. The model has not been compared against flight or wind-tunnel
data.

## Next steps

Mach-dependent Cd, a wind profile, and Monte Carlo sampling over the input
uncertainties.
