



class Match:
    """
    Represents a football match between two teams.

    This class is responsible for simulating a single match, storing the
    final score, identifying the winner, and updating team statistics.
    It is used for both group-stage and knockout-stage matches.
    """

    def __init__(self, team1, team2, is_knockout=False):
        # Store the two teams participating in the match.
        self.team1 = team1
        self.team2 = team2

        # Mark whether this match belongs to the knockout stage.
        self.is_knockout = is_knockout

        # Initialize match score and winner information.
        self.goals1 = 0
        self.goals2 = 0
        self.winner = None

    def play(self):
        """
        Simulate the match and update both the scoreline and team statistics.
        """

        # Simulate the actual game using the team-level match simulation method.
        self.goals1, self.goals2, self.winner = self.team1.simulate_match(
            self.team2,
            self.is_knockout
        )

        # Update attacking and defensive statistics for the first team.
        self.team1.for_goals += self.goals1
        self.team1.against_goals += self.goals2

        # Update attacking and defensive statistics for the second team.
        self.team2.for_goals += self.goals2
        self.team2.against_goals += self.goals1

        # In the group stage, points must be awarded based on the result.
        # Knockout matches do not award points; the winner is decided only to advance to the next round.
        if not self.is_knockout:

            # A win gives 3 points to the winning team.
            if self.goals1 > self.goals2:
                self.team1.points += 3

            elif self.goals2 > self.goals1:
                self.team2.points += 3

            # A draw gives 1 point to each team.
            else:
                self.team1.points += 1
                self.team2.points += 1

        # Return the winner of the match.
        return self.winner