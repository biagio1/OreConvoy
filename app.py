python
import streamlit as st
import pandas as pd

st.set_page_config(page_title="Ore Convoy - Fuel Block Planner", page_icon="🚀", layout="wide")

st.title("🚀 Ore Convoy — Fuel Block & Planetary Industry Planner")
st.markdown("Interactive tool to calculate **materials, ice mining requirements, and planetary chains** for Fuel Block production.")

# --- SECTION 1: PRODUCTION CALCULATOR ---
st.header("1. Fuel Block Production Calculator")

col1, col2, col3 = st.columns(3)
with col1:
    faction = st.selectbox(
        "Select Fuel Block type:",
        [
            "Nebula Fuel Block (The Directorate - State)",
            "Solar Fuel Block (The Throne - Imperial)",
            "Aether Fuel Block (The Union - Federal)",
            "Primal Fuel Block (The Clans - Republic)"
        ]
    )
with col2:
    batches = st.number_input("Number of batches to produce (1 batch = 10 Fuel Blocks):", min_value=1, value=10, step=1)
with col3:
    ice_choice = st.selectbox(
        "Select Ice type to mine:",
        [
            "Faction Ice (High-sec / Patrolled)",
            "Sun Crust (Frontier / Low-sec)",
            "Void Rime (Lawless / Null-sec)"
        ]
    )

total_fb = batches * 10
isotope_name = faction.split()[0] + " Isotopes"

# Required materials
iso_req = batches * 30
brine_req = batches * 12
cryo_req = batches * 8
gel_req = batches * 1
parts_req = batches * 1

# Yield per 20 units of refined ice
if "Faction" in ice_choice:
    yield_iso, yield_brine, yield_cryo = 8.7, 5.8, 2.9
    ice_name_map = {
        "Nebula": "Snow Lacquer (State space)",
        "Solar": "Pale Rime (Imperial space)",
        "Aether": "Sapphire Floe (Federal space)",
        "Primal": "Drift Glacier (Republic space)"
    }
    ice_name = ice_name_map[faction.split()[0]]
elif "Sun Crust" in ice_choice:
    yield_iso, yield_brine, yield_cryo = 11.6, 23.2, 11.6
    ice_name = "Sun Crust (Frontier)"
else:
    yield_iso, yield_brine, yield_cryo = 14.5, 11.7, 11.7
    ice_name = "Void Rime (Lawless)"

# Raw ice units needed (bottleneck calculation)
units_for_iso = (iso_req / yield_iso) * 20
units_for_brine = (brine_req / yield_brine) * 20
units_for_cryo = (cryo_req / yield_cryo) * 20
raw_ice_needed = round(max(units_for_iso, units_for_brine, units_for_cryo), 1)

st.subheader(f"📦 Materials needed for **{total_fb} {faction.split(' (')[0]}**")

m1, m2, m3, m4, m5 = st.columns(5)
m1.metric(isotope_name, f"{iso_req}")
m2.metric("Deep Brine", f"{brine_req}")
m3.metric("Cryoflux", f"{cryo_req}")
m4.metric("Thermal Gel (P2)", f"{gel_req}")
m5.metric("Machine Parts (P2)", f"{parts_req}")

st.info(f"⛏️ **Recommended Ice:** **{ice_name}** — Mine approx. **{raw_ice_needed} raw units** to cover all isotopes and reagents.")

st.divider()

# --- SECTION 2: ICE YIELD TABLE ---
st.header("2. Ice Refining Yield Table (per 20 units)")
df_ice = pd.DataFrame([
    {"Ice Type": "Pale Rime", "Space": "Imperial (Patrolled)", "Isotopes": "8.7 Solar", "Deep Brine": 5.8, "Cryoflux": 2.9, "Extra": "-"},
    {"Ice Type": "Snow Lacquer", "Space": "State / Directorate (Patrolled)", "Isotopes": "8.7 Nebula", "Deep Brine": 5.8, "Cryoflux": 2.9, "Extra": "-"},
    {"Ice Type": "Sapphire Floe", "Space": "Federal (Patrolled)", "Isotopes": "8.7 Aether", "Deep Brine": 5.8, "Cryoflux": 2.9, "Extra": "-"},
    {"Ice Type": "Drift Glacier", "Space": "Republic (Patrolled)", "Isotopes": "8.7 Primal", "Deep Brine": 5.8, "Cryoflux": 2.9, "Extra": "-"},
    {"Ice Type": "Sun Crust", "Space": "Frontier (Low-sec)", "Isotopes": "11.6 Solar/Nebula/Aether + 5.8 Primal", "Deep Brine": 23.2, "Cryoflux": 11.6, "Extra": "-"},
    {"Ice Type": "Void Rime", "Space": "Lawless (Null-sec)", "Isotopes": "14.5 of ALL 4 isotopes", "Deep Brine": 11.7, "Cryoflux": 11.7, "Extra": "11.6 Bastion Clathrates"},
])
st.dataframe(df_ice, use_container_width=True, hide_index=True)

st.divider()

# --- SECTION 3: PLANETARY INDUSTRY CHAINS ---
st.header("3. Planetary Industry Chains (Optimal 3-Planet Setup)")

c1, c2 = st.columns(2)
with c1:
    st.subheader("🧪 Thermal Gel (4 units/hour)")
    st.markdown("""
    * **Planet 1 (Ice or Oceanic):** Extract **4,800 Drift Plankton** → *Basic Facility* → **30 Green Mass**
    * **Planet 2 (Gas, Ice, Oceanic, Storm, Temperate):** Extract **4,800 Brine Pools** → *Basic Facility* → **30 Clean Water**
    * **Assembly:** **30 Green Mass + 30 Clean Water** in *Advanced Manufacturing Facility* = **4 Thermal Gel/hr**
    * 💡 *Pro Tip:* On an **Oceanic or Ice** planet you can extract both and produce Thermal Gel on **1 single planet**!
    """)

with c2:
    st.subheader("⚙️ Machine Parts (4 units/hour)")
    st.markdown("""
    * **Planet 2 (Barren, Gas, Storm, Temperate):** Extract **4,800 Carbon Silt** → *Basic Facility* → **30 Biofuel**
    * **Planet 3 (Lava or Plasma):** Extract **4,800 Lattice Crystals** → *Basic Facility* → **30 Twisted Lattices**
    * **Assembly:** **30 Biofuel + 30 Twisted Lattices** in *Advanced Manufacturing Facility* = **4 Machine Parts/hr**
    """)

st.success("📌 **Production Note:** No BPO required! Fuel Blocks are crafted directly in the **Industry** tab of any station and burn **2 blocks/hour per active service** (any Fuel Block faction type works).")
