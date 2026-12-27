"""Municipality data model."""



class City:
    def __init__(self, name, province, latitude, longitude):
        self._name = name
        self._province = province
        self._latitude = latitude
        self._longitude = longitude
