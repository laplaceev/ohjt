import unittest
from statistics_service import StatisticsService
from player import Player

class PlayerReaderStub:
    def get_players(self):
        return [
            Player("Semenko", "EDM", 4, 12),   # points 16
            Player("Lemieux", "PIT", 45, 54),  # points 99
            Player("Kurri",   "EDM", 37, 53),  # points 90
            Player("Yzerman", "DET", 42, 56),  # points 98
            Player("Gretzky", "EDM", 35, 89)   # points 124
        ]

class TestStatisticsService(unittest.TestCase):
    def setUp(self):
        # annetaan StatisticsService-luokan oliolle "stub"-luokan olio
        self.stats = StatisticsService(
            PlayerReaderStub()
        )

    def test_search_found_exact(self):
        p = self.stats.search("Semenko")
        self.assertIsNotNone(p)
        self.assertEqual(p.name, "Semenko")

    def test_search_substring_returns_first_match(self):
        p = self.stats.search("Kur")
        self.assertIsNotNone(p)
        self.assertEqual(p.name, "Kurri")

    def test_search_not_found(self):
        self.assertIsNone(self.stats.search("Nonexistent"))

    def test_team_found(self):
        team = self.stats.team("EDM")
        self.assertEqual(len(team), 3)
        self.assertTrue(all(p.team == "EDM" for p in team))

    def test_team_empty(self):
        self.assertEqual(self.stats.team("NYR"), [])

    def test_top_zero_negative(self):
        self.assertEqual(self.stats.top(0), [])
        self.assertEqual(self.stats.top(-3), [])

    def test_top_exact_and_order(self):
        top3 = self.stats.top(3)
        self.assertEqual(len(top3), 3)
        # Expected order by points: Gretzky (124), Lemieux (99), Yzerman (98)
        self.assertEqual(top3[0].name, "Gretzky")
        self.assertEqual(top3[1].name, "Lemieux")
        self.assertEqual(top3[2].name, "Yzerman")

    def test_top_more_than_available(self):
        top10 = self.stats.top(10)
        self.assertEqual(len(top10), 5)
        self.assertCountEqual([p.name for p in top10],
                              ["Semenko", "Lemieux", "Kurri", "Yzerman", "Gretzky"])

if __name__ == "__main__":
    unittest.main()