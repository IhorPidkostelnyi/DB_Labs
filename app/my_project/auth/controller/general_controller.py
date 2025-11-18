from app.my_project.auth.service.general_service import GeneralService

class GeneralController:
    def __init__(self):
        self.service = GeneralService()

    def find_all_airlines(self):
        return self.service.get_all_airlines()

    def create_airline(self, data):
        self.service.create_airline(data)
        return {"message": "Airline created successfully"}

    def delete_airline(self, airline_id):
        self.service.delete_airline(airline_id)
        return {"message": "Airline deleted successfully"}

    def find_flights_by_airline(self, airline_name):
        return self.service.get_flights_by_airline(airline_name)

    def find_crew_by_instance(self, instance_id):
        return self.service.get_crew_by_instance(instance_id)