# Aero Sim Lab

Two small engineering simulators with the governing equations written down, the
numerical cores under test, and a Streamlit UI for sweeping parameters.

| Tool | What it answers | Run |
|---|---|---|
| [Rocket trajectory](rocket/README.md) | How high and how far does a sounding rocket go, and what is peak dynamic pressure? | `streamlit run rocket/app.py` |
| [1D thermal slab](thermal/README.md) | When does the back face of a heated wall cross a temperature limit? | `streamlit run thermal/app.py` |

Equations and assumptions are in [rocket/docs/model.md](rocket/docs/model.md)
and [thermal/docs/model.md](thermal/docs/model.md).

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest -q                        # 7 tests, about 10 s
```

There is no hosted demo. Both tools run locally in a browser from the commands
above; the Streamlit Cloud deployment of this repo sits behind a sign-in wall,
so it is not linked here.

## Rocket trajectory

Point mass in the vertical plane, with thrust, quadratic drag, gravity, and
linear propellant burn. Integrated with fixed-step RK4. Thrust follows the
launch angle until the vehicle reaches a set speed, then follows velocity, which
is a crude stand-in for a gravity turn.

At the app's default inputs (120 kg, 55 kg propellant, 2.6 kN for 18 s, 83
degrees, Cd 0.45, 0.02 m^2) it returns apogee 3,104 m, range 11,265 m, max-q
61.0 kPa, impact at 60.6 s.

**Thrust follows velocity with no pitch program, so the turn is aggressive and
launch angle dominates the answer.** Holding everything else at the defaults:

| Launch angle | Apogee | Range |
|---|---:|---:|
| 90 deg | 6,551 m | 0 m |
| 89 deg | 6,430 m | 3,148 m |
| 85 deg | 4,355 m | 10,616 m |
| 83 deg | 3,104 m | 11,265 m |
| 80 deg | 1,688 m | 10,205 m |

One degree off vertical buys 3.1 km of range. That sensitivity is a property of
the thrust-alignment model rather than of real sounding rockets, which hold an
attitude through the early climb. Raising the align-speed slider delays the turn
and recovers most of the altitude: at 400 m/s the same inputs reach 6,415 m.

## 1D thermal slab

Transient conduction through a plane wall. The hot face takes a fixed heat flux,
the back face is adiabatic, and material properties are constant. Explicit FTCS
with the timestep held under the stability limit.

Baseline case (steel-like: k 50 W/mK, 7,800 kg/m^3, cp 500 J/kgK, 10 mm thick,
50 kW/m^2, limit 400 K) crosses the limit at 79.3 s, on a 51-node grid with
dx 0.200 mm and dt 0.624 ms.

Both boundaries use ghost nodes. The adiabatic face is worth a note, because the
obvious shortcut is wrong: setting the last node equal to its neighbour looks
like a zero gradient and runs fine, but it adds heat the flux boundary never
supplied. Over a 2 s baseline run the slab ends up holding 0.43% more energy
than entered it, and the back face crosses its limit about a second early. The
ghost-node form conserves energy to within rounding, and
`test_back_face_conserves_energy` fails if that regresses.

## Tests

```bash
pytest -q                 # everything
pytest rocket/tests -q    # trajectory trend checks
pytest thermal/tests -q   # solver trends plus the energy balance
```

The rocket tests check that impact follows apogee, that mass stops at dry mass,
and that more thrust raises apogee. The thermal tests check that higher flux
heats faster, that a thicker wall takes longer, that temperatures stay finite,
and that stored energy matches supplied energy.

These are trend and conservation checks rather than validation against
measured flight or test data, which neither model has been compared to.

## Layout

```
rocket/     trajectory simulator (src, tests, docs, Streamlit app)
thermal/    heated slab transient (src, tests, docs, Streamlit app)
pages/      multipage wrappers so both tools share one Streamlit process
streamlit_app.py   landing page for the multipage app
```

## Known limitations

Rocket: no attitude dynamics or aerodynamic moments, no staging, wind,
throttling, or gimbal control, and Cd is constant with Mach.

Thermal: one-dimensional, constant properties, no radiation or phase change,
and the hot face takes a fixed flux rather than a convective condition.
