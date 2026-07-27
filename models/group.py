import random

from models.match import Match




class Group:
    """
    Represents a World Cup group containing four teams.
    Responsible for adding teams, playing group-stage matches,
    and ranking teams based on their performance.
    """

    def __init__(self, name):
        # Store the group label (A, B, C, ...) and initialize an empty team list.
        self.name = name
        self.teams = []

    def add_team(self, team):
        # Assign the team to this group and keep it in the group's team list.
        team.group = self.name
        self.teams.append(team)

    def play_matches(self):
        """
        Simulate all round-robin matches inside the group.
        Each team plays every other team exactly once.
        """

        # Use a nested loop to generate every unique pair of teams in the group.
        for i in range(len(self.teams)):

            for j in range(i + 1, len(self.teams)):
                # Create and play the match between the two selected teams.
                match = Match(self.teams[i], self.teams[j])
                match.play()

    def standings(self):
        """
        Return the group table sorted by:
        1) Points
        2) Goal difference
        3) Goals scored
        4) If drawn select randomly
        """

        # Shuffle first so teams with identical statistics do not always keep the same order.
        # This helps avoid a fixed bias when teams are completely tied.
        random.shuffle(self.teams)

        # Sort teams by tournament ranking rules: points, then goal difference, then goals scored.
        self.teams.sort(
            key=lambda team: (
                team.points,
                team.goal_difference(),
                team.for_goals
            ),
            reverse=True
        )

        return self.teams