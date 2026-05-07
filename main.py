class GPS CoordinateAnalyzer:
    def __init__(self, latitude, longitude):
        self.latitude = latitude
        self.longitude = longitude

    def get_hemisphere(self):
        if self.latitude > 0:
            return "North"
        elif self.latitude < 0:
            return "South"
        else:
            return "Equator"

    def get_quadrant(self):
        if self.longitude > 0 and self.latitude > 0:
            return "NE"
        elif self.longitude < 0 and self.latitude > 0:
            return "NW"
        elif self.longitude > 0 and self.latitude < 0:
            return "SE"
        elif self.longitude < 0 and self.latitude < 0:
            return "SW"
        elif self.longitude == 0 and self.latitude > 0:
            return "N"
        elif self.longitude == 0 and self.latitude < 0:
            return "S"
        elif self.longitude > 0 and self.latitude == 0:
            return "E"
        elif self.longitude < 0 and self.latitude == 0:
            return "W"

    def get_distance_from_equator(self):
        return abs(self.latitude)

    def get_distance_from_prime_meridian(self):
        return abs(self.longitude)

class GPSAnalyzerApp:
    def __init__(self):
        self.coordinates = []

    def add_coordinate(self, latitude, longitude):
        self.coordinates.append(GPS_CoordinateAnalyzer(latitude, longitude))

    def analyze_coordinates(self):
        for coordinate in self.coordinates:
            print(f"Latitude: {coordinate.latitude}, Longitude: {coordinate.longitude}")
            print(f"Hemisphere: {coordinate.get_hemisphere()}")
            print(f"Quadrant: {coordinate.get_quadrant()}")
            print(f"Distance from Equator: {coordinate.get_distance_from_equator()}")
            print(f"Distance from Prime Meridian: {coordinate.get_distance_from_prime_meridian()}")
            print()

app = GPSAnalyzerApp()
app.add_coordinate(40.7128, -74.0060)
app.add_coordinate(-33.9188, 151.2093)
app.add_coordinate(51.5074, -0.1278)
app.add_coordinate(37.7749, -122.4194)
app.analyze_coordinates()