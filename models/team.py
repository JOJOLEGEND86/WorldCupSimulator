import numpy as np
import random





class Team:
    """
    Represents a national football team.

    This class stores the team's core attributes, tournament statistics,
    and the logic required to simulate a match against another team.
    """

    def __init__(self, name, attack, defense, rank):
        # Basic team information loaded from the CSV file.
        self.name = name
        self.attack = attack
        self.defense = defense
        self.rank = rank

        # Tournament statistics used during the group stage and standings.
        self.for_goals = 0
        self.against_goals = 0
        self.points = 0

        # The group label (A to H) is assigned later during the draw.
        self.group = ""

    def goal_difference(self):
        """
        Return the current goal difference for the team.
        Goal difference is calculated as goals scored minus goals conceded.
        """
        return self.for_goals - self.against_goals

    def reset_stats(self):
        """
        Reset the statistical values that belong to match performance only.

        This method is useful when starting a new tournament while keeping
        the team identity and rating information unchanged.
        """
        self.for_goals = 0
        self.against_goals = 0
        self.points = 0

    def __str__(self):
        # Return the team name when the object is printed.
        return self.name

    def __repr__(self):
        # Return the team name in interactive sessions and debugging output.
        return self.name

    def simulate_match(self, opponent, is_knockout=False):
        """
        Simulate a football match between this team and an opponent.

        A Poisson-based model is used to generate goals for both teams.
        The simulation behaves differently depending on the match type:

        - Group stage: a draw is allowed.
        - Knockout stage: extra time and penalties are used if the match ends level.

        Returns:
            tuple: (self_goals, opponent_goals, winner)
        """

        # Estimate the attacking strength of this team against the opponent.
        power_self = (
                (self.attack - opponent.defense) / 35
        )

        # Compute the expected number of goals for this team.
        lambda_self = (
                (self.attack / 100) * 1.5
                + (1 - opponent.defense / 100) * 0.8
                + power_self
        )

        # Ensure the expected value never becomes unrealistically small.
        lambda_self = max(0.2, lambda_self)

        # Estimate the attacking strength of the opponent against this team.
        power_opponent = (
                (opponent.attack - self.defense) / 35
        )

        # Compute the opponent's expected number of goals.
        lambda_opponent = (
                (opponent.attack / 100) * 1.5
                + (1 - self.defense / 100) * 0.8
                + power_opponent
        )

        # Again, keep the value within a reasonable lower bound.
        lambda_opponent = max(0.2, lambda_opponent)

        # Generate the actual score using a Poisson distribution.
        self_goals = np.random.poisson(lambda_self)
        opponent_goals = np.random.poisson(lambda_opponent)

        # In the group stage, the match can end in a draw.
        if not is_knockout:

            if self_goals > opponent_goals:
                winner = self

            elif opponent_goals > self_goals:
                winner = opponent

            else:
                winner = None

            return self_goals, opponent_goals, winner

        # Knockout stage logic starts here:

        # If there is already a winner in normal time, return immediately.
        if self_goals != opponent_goals:
            winner = self if self_goals > opponent_goals else opponent
            return self_goals, opponent_goals, winner

        # If the match is tied, simulate extra time with reduced scoring rates.
        extra_lambda_self = lambda_self * 0.33 # Extra times are a third of a 90-min game
        extra_lambda_opponent = lambda_opponent * 0.33

        extra_self = np.random.poisson(extra_lambda_self)
        extra_opponent = np.random.poisson(extra_lambda_opponent)

        # Add Extra times goals to the game goals
        self_goals += extra_self
        opponent_goals += extra_opponent

        # If extra time produces a winner, return it immediately.
        if self_goals != opponent_goals:
            winner = self if self_goals > opponent_goals else opponent
            return self_goals, opponent_goals, winner

        # 5 Penalty Shootouts ( formula : P = 0.75 + (attack-defense)/250 )
        penalty_self = 0.75 + (self.attack - opponent.defense) / 250
        penalty_opponent = 0.75 + (opponent.attack - self.defense) / 250

        # Clamp penalty probabilities to keep them realistic.
        penalty_self = max(0.6, min(0.9, penalty_self))
        penalty_opponent = max(0.6, min(0.9, penalty_opponent))

        # First phase of penalties: five kicks per team.
        pscore_self = 0
        pscore_opponent = 0

        for _ in range(5):

            if random.random() < penalty_self:
                pscore_self += 1

            if random.random() < penalty_opponent:
                pscore_opponent += 1

        # Decide the winner if the shootout already has a result.
        if pscore_self > pscore_opponent:
            return self_goals, opponent_goals, self

        if pscore_self < pscore_opponent:
            return self_goals, opponent_goals, opponent

        # 1 on 1 Penalty Shootouts
        # Sudden-death penalties continue until one team scores and the other misses.
        while True:

            kick_self = random.random() < penalty_self
            kick_opponent = random.random() < penalty_opponent

            if kick_self and not kick_opponent:
                return self_goals, opponent_goals, self

            if kick_opponent and not kick_self:
                return self_goals, opponent_goals, opponent

    def reset_status(self):
        """
        Reset all tournament-related team statistics, including group assignment.

        This is useful when a completely new tournament is started.
        """

        self.for_goals = 0
        self.against_goals = 0
        self.points = 0
        self.group = ""