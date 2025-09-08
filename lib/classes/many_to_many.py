class Game:
    all_games = []
    
    def __init__(self, title):
        # Validate title
        if not isinstance(title, str):
            raise Exception("Title must be a string")
        if len(title) == 0:
            raise Exception("Title must be longer than 0 characters")
        
        self._title = title
        Game.all_games.append(self)

    @property
    def title(self):
        return self._title
    
    @title.setter
    def title(self, value):
        # Title should not be able to change after instantiation
        if hasattr(self, '_title'):
            return  # Ignore attempts to change title
        self._title = value

    def results(self):
        return [result for result in Result.all_results if result.game == self]

    def players(self):
        # Return unique list of players
        players = []
        for result in self.results():
            if result.player not in players:
                players.append(result.player)
        return players

    def average_score(self, player):
        player_results = [result for result in self.results() if result.player == player]
        if not player_results:
            return 0
        total_score = sum(result.score for result in player_results)
        return total_score / len(player_results)

class Player:
    all_players = []
    
    def __init__(self, username):
        self.username = username
        Player.all_players.append(self)

    @property
    def username(self):
        return self._username
    
    @username.setter
    def username(self, value):
        # Validate username
        if not isinstance(value, str):
            raise Exception("Username must be a string")
        if len(value) < 2 or len(value) > 16:
            raise Exception("Username must be between 2 and 16 characters")
        self._username = value

    def results(self):
        return [result for result in Result.all_results if result.player == self]

    def games_played(self):
        # Return unique list of games
        games = []
        for result in self.results():
            if result.game not in games:
                games.append(result.game)
        return games

    def played_game(self, game):
        return game in self.games_played()

    def num_times_played(self, game):
        return len([result for result in self.results() if result.game == game])

    @classmethod
    def highest_scored(cls, game):
        if not game.players():
            return None
        
        highest_player = None
        highest_average = -1
        
        for player in game.players():
            average = game.average_score(player)
            if average > highest_average:
                highest_average = average
                highest_player = player
        
        return highest_player

class Result:
    all_results = []
    
    def __init__(self, player, game, score):
        # Validate inputs
        if not isinstance(player, Player):
            raise Exception("Player must be of type Player")
        if not isinstance(game, Game):
            raise Exception("Game must be of type Game")
        if not isinstance(score, int):
            raise Exception("Score must be an integer")
        if score < 1 or score > 5000:
            raise Exception("Score must be between 1 and 5000")
        
        self._player = player
        self._game = game
        self._score = score
        Result.all_results.append(self)

    @property
    def player(self):
        return self._player

    @property
    def game(self):
        return self._game

    @property
    def score(self):
        return self._score
    
    @score.setter
    def score(self, value):
        # Score should not be able to change after instantiation
        if hasattr(self, '_score'):
            return  # Ignore attempts to change score
        self._score = value