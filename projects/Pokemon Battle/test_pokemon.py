import contextlib
import io
import unittest
from unittest.mock import patch

from pokemon import Pokemon


class ElectricTypeEffectivenessTests(unittest.TestCase):
    @staticmethod
    def create_pokemon(name, pokemon_type, attack, defense):
        return Pokemon(
            name,
            pokemon_type,
            ["Test Move"],
            {"ATTACK": attack, "DEFENSE": defense},
        )

    def run_battle(self, first, second):
        output = io.StringIO()
        with (
            patch("pokemon.time.sleep"),
            patch("pokemon.delay_print", side_effect=print),
            patch("builtins.input", return_value="1"),
            contextlib.redirect_stdout(output),
        ):
            first.fight(second)
        return output.getvalue()

    def test_electric_is_super_effective_against_water(self):
        pikachu = self.create_pokemon("Pikachu", "Electric", 7, 5)
        squirtle = self.create_pokemon("Squirtle", "Water", 3, 3)

        output = self.run_battle(pikachu, squirtle)

        self.assertEqual((pikachu.attack, pikachu.defense), (14, 10))
        self.assertEqual((squirtle.attack, squirtle.defense), (1.5, 1.5))
        self.assertIn("Its super effective!", output)

    def test_electric_advantage_works_when_water_attacks_first(self):
        squirtle = self.create_pokemon("Squirtle", "Water", 3, 3)
        pikachu = self.create_pokemon("Pikachu", "Electric", 7, 5)

        output = self.run_battle(squirtle, pikachu)

        self.assertEqual((squirtle.attack, squirtle.defense), (1.5, 1.5))
        self.assertEqual((pikachu.attack, pikachu.defense), (14, 10))
        self.assertIn("Its not very effective...", output)
        self.assertIn("Its super effective!", output)

    def test_electric_is_neutral_against_other_types(self):
        for opponent_type in ("Fire", "Grass", "Electric"):
            with self.subTest(opponent_type=opponent_type):
                pikachu = self.create_pokemon("Pikachu", "Electric", 7, 5)
                opponent = self.create_pokemon(opponent_type, opponent_type, 4, 2)

                output = self.run_battle(pikachu, opponent)

                self.assertEqual((pikachu.attack, pikachu.defense), (7, 5))
                self.assertEqual((opponent.attack, opponent.defense), (4, 2))
                self.assertIn("Its normally effective.", output)


if __name__ == "__main__":
    unittest.main()
