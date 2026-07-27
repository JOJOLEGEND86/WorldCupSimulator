
from models.match import Match



class KnockoutStage:
    """
    Represents the knockout stage of the tournament.

    This class is responsible for:
    - building the Round of 16 fixtures from qualified teams,
    - simulating each knockout round,
    - storing every match object for later display,
    - and exporting a serializable summary of the results for the UI layer.
    """

    def __init__(self, qualified):
        # Store the two qualified teams from each group.
        # The structure is expected to be something like:
        # {"A": (team1, team2), "B": (team1, team2), ...}
        self.qualified = qualified

        # Keep the match objects for each knockout round.
        # These lists are useful for bracket display and result inspection.
        self.round16_matches = []
        self.quarter_matches = []
        self.semi_matches = []

        # Keep the winning teams from each round.
        self.last16 = []
        self.quarter = []
        self.semi = []

        # Store the final match and the tournament champion.
        self.final_match = None
        self.champion = None

    def round_of_16(self):
        """
        Build and simulate the Round of 16 fixtures.

        The pairings follow the standard knockout bracket:
        group winners face runners-up from neighboring groups.
        """

        # Create the eight Round of 16 matches using the FIFA rules for qualified teams.
        self.round16_matches = [

            Match(self.qualified["A"][0], self.qualified["B"][1], True),

            Match(self.qualified["C"][0], self.qualified["D"][1], True),

            Match(self.qualified["E"][0], self.qualified["F"][1], True),

            Match(self.qualified["G"][0], self.qualified["H"][1], True),

            Match(self.qualified["B"][0], self.qualified["A"][1], True),

            Match(self.qualified["D"][0], self.qualified["C"][1], True),

            Match(self.qualified["F"][0], self.qualified["E"][1], True),

            Match(self.qualified["H"][0], self.qualified["G"][1], True),
        ]

        # Simulate each match and collect the winners in order.
        winners = []

        for match in self.round16_matches:

            winners.append(match.play())

        return winners

    def play_round(self, teams):
        """
        Simulate a knockout round for a list of qualified teams.

        The teams are assumed to be ordered correctly so that
        adjacent teams play against each other.
        """

        # Store both the played matches and the winners.
        matches = []
        winners = []

        # Pair teams two by two and simulate each fixture.
        for i in range(0, len(teams), 2):

            match = Match(teams[i], teams[i + 1], True)

            matches.append(match)

            winners.append(match.play())

        return matches, winners

    def play(self):
        """
        Simulate the full knockout stage from Round of 16 to the final.
        """

        # Round of 16
        self.last16 = self.round_of_16()

        # Quarter Finals
        self.quarter_matches, self.quarter = self.play_round(self.last16)

        # Semi Finals
        self.semi_matches, self.semi = self.play_round(self.quarter)

        # Final
        self.final_match = Match(self.semi[0], self.semi[1], True)

        # Store the tournament champion.
        self.champion = self.final_match.play()

        return self.champion

    def get_results(self):
        """
        Convert knockout-stage match objects into a dictionary format
        so the UI layer can display the bracket without depending on
        internal Match or Team objects.
        """

        def match_to_dict(match):
            # Serialize a Match object into a plain dictionary for display purposes.
            return {
                "team1": match.team1.name,
                "team2": match.team2.name,
                "goals1": match.goals1,
                "goals2": match.goals2,
                "winner": match.winner.name
            }

        # Return the complete knockout summary in a UI-friendly structure.
        return {
            "round16": [
                match_to_dict(match)
                for match in self.round16_matches
            ],
            "quarter": [
                match_to_dict(match)
                for match in self.quarter_matches
            ],
            "semi": [
                match_to_dict(match)
                for match in self.semi_matches
            ],
            "final": match_to_dict(self.final_match),
            "champion": self.champion.name
        }