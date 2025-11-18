from app.my_project.auth.dao.general_dao import GeneralDAO

class GeneralService:
    def __init__(self):
        self.dao = GeneralDAO()

    def get_all_airlines(self):
        return [a.to_dict() for a in self.dao.get_all_airlines()]

    def create_airline(self, data):
        self.dao.create_airline(data['name'], data['iata'], data['icao'], data['country'])

    def delete_airline(self, airline_id):
        self.dao.delete_airline(airline_id)

    def get_flights_by_airline(self, airline_name):
        flights = self.dao.get_flights_by_airline_name(airline_name)
        return [f.to_dict() for f in flights]

    def get_crew_by_instance(self, instance_id):
        crew = self.dao.get_crew_for_flight_instance(instance_id)
        return [c.to_dict() for c in crew]