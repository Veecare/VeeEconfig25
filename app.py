import streamlit as st
import random

# --- Electron configurations 20-50 (corrected) ---
elements = {
    20: "1s2 2s2 2p6 3s2 3p6 4s2",
    21: "1s2 2s2 2p6 3s2 3p6 4s2 3d1",
    22: "1s2 2s2 2p6 3s2 3p6 4s2 3d2",
    23: "1s2 2s2 2p6 3s2 3p6 4s2 3d3",
    24: "1s2 2s2 2p6 3s2 3p6 4s1 3d5",
    25: "1s2 2s2 2p6 3s2 3p6 4s2 3d5",
    26: "1s2 2s2 2p6 3s2 3p6 4s2 3d6",
    27: "1s2 2s2 2p6 3s2 3p6 4s2 3d7",
    28: "1s2 2s2 2p6 3s2 3p6 4s2 3d8",
    29: "1s2 2s2 2p6 3s2 3p6 4s1 3d10",
    30: "1s2 2s2 2p6 3s2 3p6 4s2",
    31: "1s2 2s2 2p6 3s2 3p6 4s2 3d10 4p1",
    32: "1s2 2s2 2p6 3s2 3p6 4s2 3d10 4p2",
    33: "1s2 2s2 2p6 3s2 3p6 4s2 3d10 4p3",
    34: "1s2 2s2 2p6 3s2 3p6 4s2 3d10 4p4",
    35: "1s2 2s2 2p6 3s2 3p6 4s2 3d10 4p5",
    36: "1s2 2s2 2p6 3s2 3p6 4s2 3d10 4p6",
    37: "1s2 2s2 2p6 3s2 3p6 4s2 3d10 4p6 5s1",
    38: "1s2 2s2 2p6 3s2 3p6 4s2 3d10 4p6 5s2",
    39: "1s2 2s2 2p6 3s2 3p6 4s2 3d10 4p6 5s2 4d1",
    40: "1s2 2s2 2p6 3s2 3p6 4s2 3d10 4p6 5s2 4d2",
    41: "1s2 2s2 2p6 3s2 3p6 4s2 3d10 4p6 5s1 4d4",
    42: "1s2 2s2 2p6 3s2 3p6 4s2 3d10 4p6 5s1 4d5",
    43: "1s2 2s2 2p6 3s2 3p6 4s2 3d10 4p6 5s2 4d4",
    44: "1s2 2s2 2p6 3s2 3p6 4s2 3d10 4p6 5s1 4d7",
    45: "1s2 2s2 2p6 3s2 3p6 4s2 3d10 4p6 5s2 4d7",
    46: "1s2 2s2 2p6 3s2 3p6 4s2 3d10 4p6 5s2 4d8",
    47: "1s2 2s2 2p6 3s2 3p6 4s2 3d10 4p6 5s1 4d10",
    48: "1s2 2s2 2p6 3s2 3p6 4s2 3d10 4p6 5s2 4d10",
    49: "1s2 2s2 2p6 3s2 3p6 4s2 3d10 4p6 5s2 4d10 5p1",
    50: "1s2 2s2 2p6 3s2 3p6 4s2 3d10 4p6 5s2 4d10 5p2"
}

# --- Session State ---
if "score" not in st.session_state:
    st.session_state.score = 0
if "current_element" not in st.session_state:
    st.session_state.current_element = random.randint(20,50)
if "last_input" not in st.session_state:
    st.session_state.last_input = ""
if "electrons_state" not in st.session_state:
    st.session_state.electrons_state = {}

st.title("Electron Configuration Game 20–50")
st.write(f"**Atomic Number:** {st.session_state.current_element}")

# --- Text Input Mode ---
user_input = st.text_input("Enter full electron configuration (spdf):", value=st.session_state.last_input)

if st.button("Check Answer"):
    correct_config = elements[st.session_state.current_element].replace(" ","")
    if user_input.replace(" ","") == correct_config:
        st.success("✅ Correct!")
        st.session_state.score += 1
        # Move to next element after correct answer
        st.session_state.current_element = random.randint(20,50)
        st.session_state.last_input = ""
        st.session_state.electrons_state = {}
    else:
        st.error(f"❌ Incorrect! Correct: {elements[st.session_state.current_element]}")
        st.session_state.last_input = user_input

st.write(f"Score: {st.session_state.score}")

# --- Visual Orbital Mode ---
st.subheader("Visual Orbital Fill")
orbitals_order = ["1s","2s","2p","3s","3p","4s","3d","4p","5s","4d","5p"]
electrons_needed = [2,2,6,2,6,2,10,6,2,10,6]

cols = st.columns(len(orbitals_order))
for i, orb in enumerate(orbitals_order):
    key = f"{orb}_count"
    val = st.number_input(orb, min_value=0, max_value=electrons_needed[i], value=st.session_state.electrons_state.get(orb,0), key=key)
    st.session_state.electrons_state[orb] = val

# Check visual answer
if st.button("Check Visual Answer"):
    user_config = " ".join(f"{orb}{st.session_state.electrons_state[orb]}" for orb in orbitals_order if st.session_state.electrons_state[orb]>0).replace(" ","")
    correct_config = elements[st.session_state.current_element].replace(" ","")
    if user_config == correct_config:
        st.success(f"✅ Correct! {elements[st.session_state.current_element]}")
        st.session_state.score += 1
        st.session_state.current_element = random.randint(20,50)
        st.session_state.electrons_state = {}
        st.session_state.last_input = ""
    else:
        st.error(f"❌ Incorrect! Correct: {elements[st.session_state.current_element]}")

# --- Next Element Button ---
if st.button("Next Element"):
    st.session_state.current_element = random.randint(20,50)
    st.session_state.last_input = ""
    st.session_state.electrons_state = {}
