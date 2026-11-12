
import unittest
from game import SolitaireGame


class TestSolitaireGame(unittest.TestCase):

    def test_new_game(self):
        game = SolitaireGame("english", 7)

        self.assertEqual(game.size, 7)
        self.assertEqual(game.board[3][3], 0)
        self.assertEqual(game.board[2][3], 1)
        self.assertEqual(game.board[0][0], -1)

    def test_valid_move(self):
        game = SolitaireGame("english", 7)

        # Valid move into the empty center
        self.assertTrue(game.is_valid_move(1, 3, 3, 3))

        # Invalid moves
        self.assertFalse(game.is_valid_move(0, 3, 2, 3))
        self.assertFalse(game.is_valid_move(0, 3, 3, 3))
        self.assertFalse(game.is_valid_move(3, 3, 1, 3))

    def test_make_move(self):
        game = SolitaireGame("english", 7)

        result = game.make_move(1, 3, 3, 3)

        self.assertTrue(result)
        self.assertEqual(game.board[1][3], 0)
        self.assertEqual(game.board[2][3], 0)
        self.assertEqual(game.board[3][3], 1)

    def test_game_not_over(self):
        game = SolitaireGame("english", 7)

        self.assertFalse(game.is_game_over())

    def test_game_over(self):
        game = SolitaireGame("english", 7)

        # Clear the board
        for row in range(game.size):
            for col in range(game.size):
                if game.board[row][col] != -1:
                    game.board[row][col] = 0

        # Leave one peg
        game.board[3][3] = 1

        self.assertTrue(game.is_game_over())

    def test_get_valid_moves(self):
        game = SolitaireGame("english", 7)
        moves = game.get_valid_moves()
        self.assertEqual(len(moves), 4)

    def test_auto_play(self):
        game = SolitaireGame("english", 7)
        auto_play = game.auto_play()
        self.assertEqual(auto_play, True)
        self.assertEqual(game.board[3][3], 1)

    def test_play_until_game_is_over(self):
        game = SolitaireGame("english", 7)
        game.play_until_game_over()
        self.assertTrue(game.is_game_over())

    def test_randomize_board(self):
        game = SolitaireGame("english", 7)
        randomize = game.randomize_board()
        self.assertTrue(randomize)
        self.assertEqual(sum(row.count(1) for row in game.board), 31)

    def test_save_game(self):
        game = SolitaireGame("english",7)
        game.make_move(1,3,3,3)
        game.save_game()

        self.assertEqual(open("game_record.txt", "r").readline().strip(), "english")

    def test_load_game(self):
        game = SolitaireGame("english",7)
        game.make_move(1,3,3,3)
        game.save_game()
        game = SolitaireGame("diamond",5)
        game.load_game()
        self.assertEqual(game.board_type, "english")
        self.assertEqual(game.size, 7)
        self.assertEqual(game.board[3][3],1)

    def test_replay_game(self):
        game = SolitaireGame("english",7)
        game.make_move(1,3,3,3)
        game.save_game()
        game = SolitaireGame("diamond",5)
        moves = game.replay_game()
        self.assertEqual(game.board_type, "english")
        self.assertEqual(game.size, 7)
        self.assertEqual(game.board[3][3],0)
        self.assertEqual(moves, [(1,3,3,3)])
        self.assertEqual(game.move_history, [])
if __name__ == "__main__":
    unittest.main()
