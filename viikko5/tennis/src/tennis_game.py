deuce_score = 3
score_to_win = 4
points_to_win_by = 2


class TennisGame:
    def __init__(self, player1_name, player2_name):
        self.player1_name = player1_name
        self.player2_name = player2_name
        self.player1_score = 0
        self.player2_score = 0

    def won_point(self, player_name):
        if player_name == "player1":
            self.player1_score = self.player1_score + 1
        else:
            self.player2_score = self.player2_score + 1

    def get_score(self):
        score_names = ("Love", "Fifteen", "Thirty", "Forty")

        if self.player1_score == self.player2_score:
            if self.player1_score >= deuce_score:
                return "Deuce"
            return f"{score_names[self.player1_score]}-All"

        if self.player1_score >= score_to_win or self.player2_score >= score_to_win:
            score_difference = self.player1_score - self.player2_score
            if score_difference == 1:
                return "Advantage player1"
            if score_difference == -1:
                return "Advantage player2"
            if score_difference >= points_to_win_by:
                return "Win for player1"
            else:
                return "Win for player2"

        return f"{score_names[self.player1_score]}-{score_names[self.player2_score]}"
