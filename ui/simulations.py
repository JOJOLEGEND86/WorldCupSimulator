"""
Utility function for running multiple World Cup simulations.

This module executes the tournament repeatedly and collects
championship statistics for visualization in the UI.
"""

import streamlit as st

from simulator_worldcup import WorldCupSimulator
from models.knockout import KnockoutStage




def run_simulations(n=1000):
    """
    Run the complete tournament simulation multiple times.

    Each simulation is independent and starts with a fresh tournament.
    The function returns the number of championships won by each team.
    """

    # Store the championship count for every team.
    champions = {}

    # Repeat the tournament simulation the requested number of times.
    for _ in range(n):

        # Create a new simulator instance so every run is completely independent.
        simulator = WorldCupSimulator()

        try:

            # Load the original team dataset before starting a new tournament.
            simulator.load_teams("teams_worldcup_2026.csv")

        except Exception as e:
            # Stop the simulation immediately if the dataset cannot be loaded.
            st.error(f"Simulation aborted: {e}")

            st.stop()

        # Generate a new random group draw.
        simulator.draw_groups()

        # Simulate all group-stage matches.
        simulator.play_group_stage()

        # Determine the teams that advance to the knockout stage.
        qualified = simulator.get_qualified_teams()

        # Build and simulate the knockout stage.
        knockout = KnockoutStage(qualified)
        champion = knockout.play()

        # Increase the championship counter for the winning team.
        champions[champion.name] = champions.get(champion.name, 0) + 1

    # Return the complete championship distribution.
    return champions