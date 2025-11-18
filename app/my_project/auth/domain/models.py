class Airline:
    def __init__(self, airline_id, name, country):
        self.airline_id = airline_id
        self.name = name
        self.country = country

    def to_dict(self):
        return {
            "airline_id": self.airline_id,
            "name": self.name,
            "country": self.country
        }

class Flight:
    def __init__(self, flight_id, flight_number, airline_name):
        self.flight_id = flight_id
        self.flight_number = flight_number
        self.airline_name = airline_name

    def to_dict(self):
        return {
            "flight_id": self.flight_id,
            "flight_number": self.flight_number,
            "airline_name": self.airline_name
        }

class CrewMember:
    def __init__(self, full_name, role):
        self.full_name = full_name
        self.role = role

    def to_dict(self):
        return {"full_name": self.full_name, "role": self.role}