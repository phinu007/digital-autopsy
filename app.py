import streamlit as st

# ------------------ GLOBAL UI STYLE ------------------
st.markdown("""
<style>
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

html, body, [class*="css"]  {
    font-family: 'Inter', sans-serif;
}

.stButton>button {
    background-color: #111111;
    color: white;
    border-radius: 6px;
    padding: 0.6em 1.4em;
    border: none;
    font-size: 16px;
}
.stButton>button:hover {
    background-color: #222222;
}

.stExpander {
    border: 1px solid #e5e5e5;
    border-radius: 6px;
}

[data-testid="stMetricValue"] {
    font-size: 30px;
    font-weight: 600;
}
</style>
""", unsafe_allow_html=True)

# ------------------ PAGE SETUP ------------------
st.set_page_config(
    page_title="Digital Autopsy",
    layout="centered"
)

st.title("Digital Autopsy")
st.write("This system analyzes behavioral patterns you already generate.")
st.caption("This is not a diagnosis. It is a pattern-based inference.")

st.divider()

# ------------------ INPUTS ------------------
screen_time = st.slider("Daily screen time (hours)", 0, 16, 5)
sleep_hours = st.slider("Average sleep per night (hours)", 0, 10, 7)
notifications = st.slider("Notifications per day", 0, 200, 50)
tiredness = st.slider("How mentally tired do you feel? (1 = low, 5 = high)", 1, 5, 3)

main_app = st.selectbox(
    "Most used app category",
    ["Social Media", "Messaging", "Video Streaming", "Productivity", "Other"]
)

st.divider()

# ------------------ ANALYSIS ------------------
if st.button("Run Analysis"):

    with st.spinner("Analyzing behavioral patterns..."):
        pass

    # --------- SCORING ----------
    score = 0
    if screen_time > 6:
        score += 2
    if sleep_hours < 6:
        score += 3
    if notifications > 80:
        score += 2
    if main_app == "Social Media":
        score += 2
    score += tiredness * 1.5

    # --------- RESULT ----------
    st.subheader("Analysis Result")

    if score <= 4:
        result_text = "Your cognitive load appears stable."
    elif score <= 8:
        result_text = "You are showing early signs of cognitive overload."
    else:
        result_text = "Your patterns are consistent with high mental fatigue."

    st.write(result_text)

    # --------- EXPLAINABILITY ----------
    with st.expander("Why this result?"):
        reasons = []

        if screen_time > 6:
            reasons.append("High daily screen time")
        if sleep_hours < 6:
            reasons.append("Reduced sleep duration")
        if notifications > 80:
            reasons.append("Frequent notification interruptions")
        if main_app == "Social Media":
            reasons.append("High engagement with social media")
        if tiredness >= 4:
            reasons.append("Self-reported mental fatigue")

        if reasons:
            st.write("This result was influenced by:")
            for r in reasons:
                st.write(f"- {r}")
        else:
            st.write("No strong negative behavioral patterns were detected.")

    st.markdown("###")

    # --------- ATTENTION STATE ----------
    fragmentation = min(100, int((notifications * 0.5) + (screen_time * 5)))

    st.subheader("Attention State")
    st.metric("Attention Fragmentation Index", f"{fragmentation} / 100")

    st.markdown("###")

    # --------- TRADE-OFF ENGINE ----------
    st.subheader("What must change")

    tradeoffs = []

    if notifications > 60:
        tradeoffs.append("Reduce notifications by approximately 30–40%")
    if sleep_hours < 7:
        tradeoffs.append("Increase sleep by approximately 1–1.5 hours")
    if screen_time > 7:
        tradeoffs.append("Reduce late-night screen exposure")

    if tradeoffs:
        st.write(
            "Based on your current patterns, reducing cognitive load requires at least one of the following:"
        )
        for t in tradeoffs[:2]:
            st.write(f"- {t}")

        st.caption(
            "These changes compete with time, availability, or social responsiveness."
        )
    else:
        st.write("No immediate trade-offs are required based on current patterns.")

    st.markdown("###")

    # --------- COUNTERFACTUAL ----------
    st.subheader("If nothing changes")

    if score >= 6:
        st.write(
            "If these patterns continue unchanged, fragmented attention is likely to become your default baseline."
        )
    else:
        st.write(
            "If these patterns remain stable, current cognitive balance is likely to be maintained."
        )

    st.markdown("###")

    # --------- BLAME REMOVAL ----------
    st.subheader("What this is not")

    st.write("- This is not a motivation problem.")
    st.write("- This is not a discipline failure.")
    st.write("- This is not an individual flaw.")

    st.caption(
        "It reflects an interaction between human limits and persuasive digital systems."
    )

    st.divider()

    # --------- FINAL LINE ----------
    st.caption(
        "This system did not discover anything new. "
        "It only connected signals that already exist."
    )

    st.markdown("<br><br>", unsafe_allow_html=True)
