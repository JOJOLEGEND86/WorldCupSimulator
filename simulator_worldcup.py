# ======================================
# دانشجو: Arman Pour Hossein
# شماره دانشجویی: 404130503
# عنوان پروژه: World Cup 2026 Simulator
# تاریخ تحویل: 1405/05/03
# ======================================



# Standard library imports for file handling, randomness, and launching the Streamlit app
import csv
import random


from models.team import Team
from models.group import Group




class WorldCupSimulator:
    """World Cup Simulator."""
    """
    Manages the full World Cup simulation workflow, including:
    loading teams from CSV, drawing groups, running the group stage,
    selecting qualified teams, and running repeated tournament simulations.
    """

    def __init__(self):
        # Initialize empty containers for teams and groups.
        self.teams = []
        self.groups = []

    def load_teams(self, filename):
        """
        Load team data from a CSV file and create Team objects from each row.

        The CSV file is expected to contain the following columns:
        Team, Attack, Defense, and Rank.
        """

        try:
            # Open the CSV file safely and parse it using DictReader.
            with open(filename, "r", encoding="utf-8") as file:

                reader = csv.DictReader(file)

                for row in reader:
                    # Convert each CSV row into a Team object and store it in the team list.
                    team = Team(
                        row["Team"],
                        int(row["Attack"]),
                        int(row["Defense"]),
                        int(row["Rank"])
                    )

                    self.teams.append(team)

        except FileNotFoundError:
            # for showing the user right error if file doesn't exist
            raise FileNotFoundError(
                f"CSV file'{filename}' not found. Please check the file path and try again.'"
            )

        except PermissionError:
            # Raise an error if the program cannot access the file due to permission issues.
            raise  PermissionError(
                f"Cannot access file '{filename}'. Please check the file path and try again."
            )

        except KeyError as e:
            # Raise a descriptive error if one of the expected columns is missing.
            raise ValueError(
                f"Missing required key '{e}'. Please check the file path and try again."
            )

        except Exception as e:
            # Catch any unexpected issue while loading the CSV file.
            raise RuntimeError(
                f"Unexpected error while loading teams: {e}"
            )



    def draw_groups(self):
        """
        Divide teams into four seeded pots based on ranking and draw the tournament groups randomly.
        """

        # Sort teams by rank to make sure the seeded pots are created correctly.
        self.teams.sort(key=lambda team: team.rank)

        # Split the 32 teams into four pots of eight teams each.
        pot1 = self.teams[0:8]
        pot2 = self.teams[8:16]
        pot3 = self.teams[16:24]
        pot4 = self.teams[24:32]

        # Randomize each pot to make the draw unpredictable within the seeding structure.
        random.shuffle(pot1)
        random.shuffle(pot2)
        random.shuffle(pot3)
        random.shuffle(pot4)

        # Create the standard eight World Cup group labels.
        group_names = [
            "A","B","C","D","E","F","G","H"
        ]

        # Reset the group list before creating a new draw.
        self.groups = []

        for name in group_names:

            self.groups.append(Group(name))



        for i in range(8):
            # Assign exactly one team from each pot to every group.
            self.groups[i].add_team(pot1[i])
            self.groups[i].add_team(pot2[i])
            self.groups[i].add_team(pot3[i])
            self.groups[i].add_team(pot4[i])

    def play_group_stage(self):
        """
        Simulate all matches in the group stage for every group.
        """
        for group in self.groups:
            # Run the full round-robin schedule for each group.
            group.play_matches()

    def get_qualified_teams(self):
        """
        Return the top two teams from each group after sorting the standings.
        """

        # Store the first- and second-place teams from each group.
        qualified = {}

        for group in self.groups:
            # Rank teams based on points, goal difference, and goals scored.
            table = group.standings()
            # Save the two qualified teams for the knockout stage.
            qualified[group.name] = (
                table[0],
                table[1]
            )

        # return the qualified dictionary.
        return qualified