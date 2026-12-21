"""Landing page for the multipage Streamlit app.

The two tools also run standalone (`streamlit run rocket/app.py`). This page
exists so both can share one process, which is what a hosted deployment needs.
"""

from __future__ import annotations

import streamlit as st

st.set_page_config(page_title="Aero Sim Lab", layout="wide")

st.title("Aero Sim Lab")
st.caption(
    "Two engineering simulators: launch trajectory dynamics and transient "
    "wall heating."
)

st.markdown(
    """
Each tool has its governing equations written down, a numerical core under test,
and a UI for sweeping parameters. Pick one from the sidebar.
"""
)

left, right = st.columns(2)

with left:
    st.subheader("Rocket trajectory")
    st.markdown(
        """
Point mass in the vertical plane with thrust, quadratic drag, and linear
propellant burn. Thrust follows the launch angle on the rail, then velocity.

- **Numerics:** fixed-step RK4
- **Reports:** apogee, range, max-q, impact time
- **Watch:** launch angle dominates the answer, so move it a degree at a time
"""
    )
    st.page_link("pages/1_Rocket_Trajectory.py", label="Open rocket trajectory")

with right:
    st.subheader("1D thermal transient")
    st.markdown(
        """
Conduction through a wall taking a fixed surface heat flux, with an adiabatic
back face. Reports when the back face crosses a temperature limit.

- **Numerics:** explicit FTCS under the stability limit
- **Reports:** T(x) profiles, back-face temperature, time to limit
- **Watch:** the stable timestep shrinks with the square of the node spacing
"""
    )
    st.page_link("pages/2_Thermal_Slab.py", label="Open thermal slab")

st.divider()
st.markdown(
    "Source: [github.com/ohmppatel920/aero-sim-lab]"
    "(https://github.com/ohmppatel920/aero-sim-lab)"
)
