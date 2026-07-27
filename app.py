# ======================================
# دانشجو: Arman Pour Hossein
# شماره دانشجویی: 404130503
# عنوان پروژه: World Cup 2026 Simulator
# تاریخ تحویل: 1405/05/03
# ======================================



# External libraries
import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st
from streamlit_option_menu import option_menu

# Project modules
from simulator_worldcup import WorldCupSimulator
from models.knockout import KnockoutStage

# UI helper modules
from ui.group_table import show_group_tables
from ui.bracket import draw_bracket
from ui.simulations import run_simulations






st.set_page_config(
    page_title="World Cup Simulator",
    page_icon="🏆",
    layout="wide"
)

# Initialize session state variables.
# These values persist between Streamlit reruns.
if "simulator" not in st.session_state:
    st.session_state.simulator = WorldCupSimulator()

if "teams_loaded" not in st.session_state:
    st.session_state.teams_loaded = False

if "groups_drawn" not in st.session_state:
    st.session_state.groups_drawn = False

if "group_stage_played" not in st.session_state:
    st.session_state.group_stage_played = False

if "tournament_played" not in st.session_state:
    st.session_state.tournament_played = False

if "champion" not in st.session_state:
    st.session_state.champion = None

if "knockout" not in st.session_state:
    st.session_state.knockout = None

# Main page header.
st.title("🏆 FIFA World Cup Simulator")
st.markdown("---")

# Sidebar navigation menu.
with st.sidebar:

    selected = option_menu(
        menu_title="Main Menu",

        options=[
            "Home",
            "Load Teams",
            "Draw Groups",
            "Play Group Stage",
            "Play Tournament",
            "Simulations",
            "Knockout Bracket",
            "New Tournament"
        ],

        icons=[
            "house",
            "file-earmark-arrow-up",
            "shuffle",
            "people",
            "trophy",
            "graph-up",
            "diagram-3",
            "arrow-clockwise",
        ],

        menu_icon="list",

        default_index=0,
    )




# ==========================
# Home Page
# ==========================
if selected == "Home":

    st.header("🏠 Home")

    st.write("""
Welcome to the FIFA World Cup Simulator!

This project simulates the FIFA World Cup 2026.

Choose an option from the left menu.
""")

# ==========================
# Load Teams Page
# ==========================
elif selected == "Load Teams":

    st.header("📂 Load Teams")

    if st.button("Load teams_worldcup_2026.csv"):

        # Load the team dataset from the CSV file.
        try:

            simulator = WorldCupSimulator()
            simulator.load_teams("teams_worldcup_2026.csv")

            # Save the simulator instance for future pages.
            st.session_state.simulator = simulator

        except FileNotFoundError:
            st.error("❌ teams_worldcup_2026.csv not found."
                        " please make sure the file exists in the correct location "
                        "and with 'teams_worldcup_2026.csv' name.")

        except Exception as e:

            st.error(f"❌ Error : {e}")

        else:

            # Reset the tournament state after loading a new dataset.
            st.session_state.teams_loaded = True
            st.session_state.groups_drawn = False
            st.session_state.group_stage_played = False
            st.session_state.tournament_played = False

            st.session_state.champion = None
            st.session_state.knockout = None
            st.session_state.knockout_data = None
            st.session_state.simulation_results = None

            st.success("✅ File uploaded successfully!")

            # Prepare the loaded team information for display.
            data = []

            for team in simulator.teams:
                data.append({
                    "Team": team.name,
                    "Attack": team.attack,
                    "Defense": team.defense,
                    "Rank": team.rank
                })

            # Display the loaded teams as a table.
            df = pd.DataFrame(data)

            st.dataframe(df, use_container_width=True)


# ==========================
# Draw Groups Page
# ==========================
elif selected == "Draw Groups":

    st.header("🎲 Draw Groups")

    simulator = st.session_state.simulator

    if not st.session_state.teams_loaded:

        st.warning("Please load teams first.")

    else:
        if st.button("Draw Groups"):

            try:
                # Randomly assign all teams to eight groups.
                simulator.draw_groups()

            except Exception as e:

                st.error(str(e))

                st.stop()

            else:

                st.session_state.groups_drawn = True

                if st.session_state.groups_drawn:

                    # Display the generated groups.
                    cols = st.columns(4)

                    for i, group in enumerate(simulator.groups):

                        with cols[i % 4]:

                            with st.container(border=True):
                                st.markdown(f"## 🏆 Group {group.name}")

                                st.divider()

                                for team in group.teams:
                                    st.write(f"⚽ {team.name}")

                st.success("✅ Groups drawn successfully!")


# ==========================
# Group Stage Page
# ==========================
elif selected == "Play Group Stage":

    st.header("⚽ Play Group Stage")

    simulator = st.session_state.simulator

    if not st.session_state.teams_loaded:

        st.warning("⚠️ Please load teams first.")

    elif not st.session_state.groups_drawn:

        st.warning("⚠️ Please draw groups first.")

    else:

        if not st.session_state.group_stage_played:

            if st.button("Play Group Stage"):
                # Simulate every match in the group stage.
                simulator.play_group_stage()

                st.session_state.group_stage_played = True

                st.rerun()

        if st.session_state.group_stage_played:
            # Display the final group standings.
            show_group_tables(simulator.groups)


# ==========================
# Knockout Stage Page
# ==========================
elif selected == "Play Tournament":

    st.header("🏆 Play Tournament")

    simulator = st.session_state.simulator

    if not st.session_state.group_stage_played:

        st.warning("Please play the group stage first.")

    else:
        if (not st.session_state.tournament_played
            or st.session_state.knockout_data is None
        ):

            if st.button("Play Tournament"):
                # Retrieve the qualified teams from each group.
                qualified = simulator.get_qualified_teams()

                # Create and simulate the knockout stage.
                knockout = KnockoutStage(qualified)

                knockout.play()

                # Store the results for later visualization.
                st.session_state.knockout_data = knockout.get_results()

                # print(knockout.__dict__)

                st.session_state.knockout = knockout
                st.session_state.tournament_played = True



                st.rerun()

        if st.session_state.tournament_played:

            data = st.session_state.knockout_data

            # Display the tournament champion and the final score.
            st.success(f"🏆 Champion: {data['champion']}")

            final = data["final"]

            st.info(
                f"{final['team1']} {final['goals1']} - {final['goals2']} {final['team2']}"
            )



# ==========================
# Simulation Page
# ==========================
elif selected == "Simulations":

    # Display the simulation page.
    st.header("📊 Simulations")

    # Simulations require the team dataset to be loaded first.
    st.subheader("Simulation Settings")

    if not st.session_state.teams_loaded:

        st.warning("Please load teams first.")

        st.stop()

    # Let the user choose how many tournaments should be simulated.
    simulations = st.number_input(
        "Number of Simulations",
        value=1000,
        step=100
    )

    # Run the requested number of tournament simulations.
    if st.button("Run Simulations"):

        # Validate the user input.
        if simulations < 0 or simulations== 0:

            st.error("❌ Number of simulations must be bigger than zero.")

            st.stop()

        if simulations > 10000:

            st.error("❌ Number of simulations must be smaller than 10000.")

            st.stop()

        # Execute the simulations and collect championship statistics.
        with st.spinner("Running Simulations..."):

            # Run multiple independent tournaments.
            champions = run_simulations(simulations)

            # Convert the simulation results into a DataFrame.
            df = pd.DataFrame(
                champions.items(),
                columns=["Team", "Titles"]
            )

            # Calculate each team's championship probability.
            df["Probability"] = df["Titles"] / simulations * 100

            # Sort teams from the highest to the lowest probability.
            df = df.sort_values(
                by="Probability",
                ascending=False
            ).reset_index(drop=True)

            # Display the three most successful teams.
            st.subheader("🥇 Top 3 Favorites")

            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric(
                    "1st",
                    df.iloc[0]["Team"],
                    f"{df.iloc[0]['Probability']:.2f}%"
                )

            with col2:
                st.metric(
                    "2nd",
                    df.iloc[1]["Team"],
                    f"{df.iloc[1]['Probability']:.2f}%"
                )

            with col3:
                st.metric(
                    "3rd",
                    df.iloc[2]["Team"],
                    f"{df.iloc[2]['Probability']:.2f}%"
                )

            # Assign custom colors to the top three teams.
            colors = []

            # Gold, silver and bronze are used for the top three teams.
            for i in range(len(df)):

                if i == 0:
                    colors.append("gold")

                elif i == 1:
                    colors.append("silver")

                elif i == 2:
                    colors.append("#cd7f32")  # Bronze

                else:
                    colors.append("steelblue")

            # Create the championship probability chart.
            fig, ax = plt.subplots(figsize=(10, 10))

            # Draw a horizontal bar chart.
            bars = ax.barh(
                df["Team"],
                df["Probability"],
                color=colors
            )

            ax.set_title(
                "World Cup Championship Probability",
                fontsize=16,
                fontweight="bold"
            )

            ax.set_xlabel("Probability (%)")

            ax.invert_yaxis()

            # Display the probability next to every bar.
            for bar in bars:
                width = bar.get_width()

                ax.text(
                    width + 0.3,
                    bar.get_y() + bar.get_height() / 2,
                    f"{width:.1f}%",
                    va="center",
                    fontsize=10
                )

            ax.set_xlim(0, df["Probability"].max() + 5)

            ax.spines["top"].set_visible(False)
            ax.spines["right"].set_visible(False)

            # Render the chart inside the Streamlit application.
            st.pyplot(fig)

            st.subheader("Simulation Results")

            # Display the complete simulation results as a table.
            st.dataframe(
                df,
                use_container_width=True,
                hide_index=True
            )


# ==========================
# Knockout Bracket Page
# ==========================
elif selected == "Knockout Bracket":

    st.header("🌳 Knockout Bracket")

    # The knockout bracket is available only after the tournament is completed.
    if (not st.session_state.tournament_played
        or st.session_state.knockout_data is None
    ):

        st.warning("Please play the tournament first.")

    else:

        # Display the complete knockout bracket.
        draw_bracket(st.session_state.knockout_data)


# ==========================
# New Tournament Page
# ==========================
elif selected == "New Tournament":

    st.header("🆕 New Tournament")

    # Inform the user that all current progress will be removed.
    st.info(
        "Start a new tournament. All previous results will be deleted."
    )
    st.warning(
        "⚠️ This will delete the current tournament."
    )

    if st.button("Start New Tournament"):
        # Start a completely new tournament.

        try:

            # Create a fresh simulator instance.
            simulator = WorldCupSimulator()
            simulator.load_teams("teams_worldcup_2026.csv")

            # Replace the previous simulator with the new one.
            st.session_state.simulator = simulator

        except FileNotFoundError:
            st.error("❌ teams_worldcup_2026.csv not found."
                        " please make sure the file exists in the correct location "
                        "and with 'teams_worldcup_2026.csv' name.")

        except Exception as e:

            st.error(f"❌ Error : {e}")

        else:

            # Reset every tournament-related session state variable.
            st.session_state.teams_loaded = True
            st.session_state.groups_drawn = False
            st.session_state.group_stage_played = False
            st.session_state.tournament_played = False

            st.session_state.champion = None
            st.session_state.knockout = None
            st.session_state.knockout_data = None
            st.session_state.simulation_results = None

            st.success("✅ Tournament reset successfully!")
