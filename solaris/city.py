"""Municipality data model."""


class City:
    """An Italian municipality with its province and coordinates."""

    def __init__(self, name, province, latitude, longitude):
        self._name = name
        self._province = province
        self._latitude = latitude
        self._longitude = longitude
    
    def get_name(self):
        """Return the municipality name."""
        return self._name

    def get_province(self):
        """Return the province."""
        return self._province

    def get_coordinates(self):
        """Return the coordinates as a (latitude, longitude) tuple of floats."""
        return (float(self._latitude), float(self._longitude))
