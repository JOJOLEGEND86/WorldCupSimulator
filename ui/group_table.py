"""
UI components for displaying the World Cup group stage tables.

This module is responsible only for rendering the group standings
using Streamlit. It does not perform any tournament calculations.
"""



import pandas as pd
import streamlit as st



def show_group_tables(groups):
    """
    Display the standings of all World Cup groups.

    The groups are arranged into two columns, with each group
    displayed inside its own bordered container.
    """

    # Create two columns to display the eight groups in a balanced layout.
    cols = st.columns(2)

    # Display every group inside one of the two columns.
    for i, group in enumerate(groups):

        with cols[i % 2]:

            # Create a bordered container for the current group's table.
            with st.container(border=True):

                # Display the group title.
                st.markdown(f"### 🏆 Group {group.name}")

                # Build the table rows before converting them into a DataFrame.
                table = []

                # Retrieve the current standings and assign a position number.
                for index, team in enumerate(group.standings(), start=1):

                    # Highlight the top two teams since they qualify for the knockout stage.
                    if index <= 2:
                        position = f"🟢 {index}"
                    else:
                        position = f"⚪ {index}"

                    # Store the team's statistics as a row in the table.
                    table.append({
                        "#": position,
                        "Team": team.name,
                        "Pts": team.points,
                        "GD": team.goal_difference(),
                        "GF": team.for_goals
                    })

                # Convert the collected rows into a pandas DataFrame.
                df = pd.DataFrame(table)

                # Render the standings table in Streamlit.
                st.table(df)