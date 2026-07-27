"""
UI components for rendering the World Cup knockout bracket.

This module is responsible only for displaying the knockout stage
using Streamlit. It does not contain any tournament logic.
"""

import streamlit as st


def spacer(height=40):
    """
    Insert an empty vertical space between UI elements.

    This helper is used to align the knockout bracket visually by
    adding customizable spacing between match cards.
    """

    # Create an empty HTML block with a custom height.
    st.markdown(f"<div style='height:{height}px'></div>", unsafe_allow_html=True)

def draw_match_card(match):
    """
    Display a single match card.

    The winning team is highlighted using Streamlit's success style,
    while the losing team is displayed normally.
    """

    # Determine which team won the match.
    winner = match["winner"]

    # Draw the match inside a bordered container for better readability.
    with st.container(border=True):

        # Highlight the winning team in green.
        if winner == match["team1"]:
            st.success(f"⚽ {match['team1']}   {match['goals1']}")
            st.write(f"{match['team2']}   {match['goals2']}")
        else:
            # Highlight the second team when it is the winner.
            st.write(f"{match['team1']}   {match['goals1']}")
            st.success(f"⚽ {match['team2']}   {match['goals2']}")

def draw_column(title, matches, gap=0):
    """
    Display one complete knockout stage column.

    Each column contains all matches for a specific tournament round,
    such as the Round of 16 or Quarter Finals.
    """

    # Display the stage title.
    st.subheader(title)

    for i, match in enumerate(matches):
        # Insert vertical spacing before every match except the first one.
        if i != 0:
            spacer(gap)

        # Draw the current match.
        draw_match_card(match)

        # Add a small separation after each card to improve readability.
        st.write("")
        st.write("")

def draw_bracket(data):
    """
    Render the complete knockout bracket.

    The bracket is displayed using four Streamlit columns:
    - Round of 16
    - Quarter Finals
    - Semi Finals
    - Final and Champion
    """

    # Create the four main columns of the tournament bracket.
    c1, c2, c3, c4 = st.columns(4)

    # Display the Round of 16.
    with c1:
        draw_column("Round of 16", data["round16"], gap=20)

    # Display the Quarter Finals.
    with c2:
        for _ in range(6):
            st.write("")
        draw_column("Quarter Finals", data["quarter"], gap=220)

    # Display the Semi Finals.
    with c3:
        for _ in range(18):
            st.write("")
        draw_column("Semi Finals", data["semi"], gap=630)

    # Display the Final and tournament champion.
    with c4:
        # Add vertical spacing so the final appears centered relative to the bracket.
        for _ in range(38):
            st.write("")

        st.subheader("Final")

        draw_match_card(data["final"])

        st.divider()

        # Highlight the tournament champion.
        st.success(
            f"🏆 Champion\n\n{data['champion']}"
        )