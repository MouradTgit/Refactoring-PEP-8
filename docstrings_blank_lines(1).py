# by Kami Bigdely
# Docstrings and blank lines


class OnBoardTemperatureSensor:
    """Read the temperature from an onboard sensor."""

    VOLTAGE_TO_TEMP_FACTOR = 5.6

    def __init__(self):
        pass

    def read_voltage(self):
        """Return the sensor voltage."""
        return 2.7

    def get_temperature(self):
        """Return the temperature in Celsius."""
        return self.read_voltage() * self.VOLTAGE_TO_TEMP_FACTOR


class CarbonMonoxideSensor:
    """Read and convert carbon monoxide sensor measurements."""

    VOLTAGE_TO_CO_FACTOR = 0.048

    def __init__(self, temperature_sensor):
        self.on_board_temp_sensor = temperature_sensor
        if not self.on_board_temp_sensor:
            self.on_board_temp_sensor = OnBoardTemperatureSensor()

    def get_carbon_monoxide_level(self):
        """Return the carbon monoxide level."""
        sensor_voltage = self.read_sensor_voltage()
        temperature = self.on_board_temp_sensor.get_temperature()
        self.carbon_monoxide = self.convert_voltage_to_carbon_monoxide_level(
            sensor_voltage, temperature
        )
        return self.carbon_monoxide

    def read_sensor_voltage(self):
        """Return a sample voltage in place of hardware input."""
        # In real life, it should read from hardware.
        return 2.3

    @staticmethod
    def convert_voltage_to_carbon_monoxide_level(voltage, temperature):
        """Convert voltage and temperature to a carbon monoxide level."""
        return voltage * CarbonMonoxideSensor.VOLTAGE_TO_CO_FACTOR * temperature


class DisplayUnit:
    """Display sensor readings."""

    def __init__(self):
        self.string = ''

    def display(self, msg):
        """Print a message."""
        print(msg)


class CarbonMonoxideDevice:
    """Connect the carbon monoxide sensor to a display."""

    def __init__(self, co_sensor, display_unit):
        self.carbon_monoxide_sensor = co_sensor
        self.display_unit = display_unit

    def display(self):
        """Show the current carbon monoxide level."""
        msg = ('Carbon Monoxide Level is : '
               + str(self.carbon_monoxide_sensor.get_carbon_monoxide_level()))
        self.display_unit.display(msg)


if __name__ == '__main__':
    temp_sensor = OnBoardTemperatureSensor()
    co_sensor = CarbonMonoxideSensor(temp_sensor)
    display_unit = DisplayUnit()
    co_device = CarbonMonoxideDevice(co_sensor, display_unit)
    co_device.display()
