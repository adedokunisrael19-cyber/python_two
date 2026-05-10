from unittest import TestCase

import temp_conversion
 
class TestTemperatureCheck(TestCase):
	def test_celsius_to_fahrenheit_heat(self):
        self.assertEqual(check_temperature_advisory(30, 'C', 80), "Heat alert")

    def test_celsius_to_fahrenheit_cold(self):
        self.assertEqual(check_temperature_advisory(10, 'C', 60), "Cold advisory")

    def test_fahrenheit_to_celsius_heat(self):
        self.assertEqual(check_temperature_advisory(100, 'F', 35), "Heat alert")

    def test_default_unit_celsius(self):
        self.assertEqual(check_temperature_advisory(20, threshold=70), "Cold advisory")

    def test_exact_threshold(self):
        self.assertEqual(check_temperature_advisory(0, 'C', 32), "Heat alert")