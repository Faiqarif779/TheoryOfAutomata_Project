import streamlit as st

from modules.regex_dfa import build_dfa, run_dfa, to_dot

st.set_page_config(page_title="Automata Simulator", layout="wide")
st.title("Automata Simulator")

tab_re, tab_cfg, tab_pda = st.tabs(["RE to DFA", "CFG", "PDA"])

with tab_re:
    st.caption("Use | or + for union, * for repeat, ? for optional, & for ε.")
    regex = st.text_input("Regular expression", "(a|b)*abb")
    try:
        dfa = build_dfa(regex)
    except ValueError as error:
        st.error(str(error))
    else:
        st.subheader("DFA diagram")
        st.graphviz_chart(to_dot(dfa))

        st.subheader("Transition table")
        rows = []
        for state, moves in dfa["table"].items():
            mark = ("→ " if state == dfa["start"] else "") + (
                "* " if state in dfa["accepting"] else "")
            nfa_set = "{" + ", ".join(f"q{n}" for n in dfa["subsets"][state]) + "}"
            rows.append({"State": mark + state, "NFA states": nfa_set, **moves})
        st.table(rows)
        st.caption("→ start state, * accepting state, ∅ dead state")

        st.subheader("Test a string")
        text = st.text_input("Input string (leave empty to test ε)", "aabb").strip()
        accepted, steps, message = run_dfa(dfa, text)
        if accepted:
            st.success(f"Accepted. {message}")
        else:
            st.error(f"Rejected. {message}")
        if steps:
            st.table(steps)

with tab_cfg:
    st.info("Module 2 will go here.")

with tab_pda:
    st.info("Module 3 will go here.")
