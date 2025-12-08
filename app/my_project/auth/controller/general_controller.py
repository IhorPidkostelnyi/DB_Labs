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
    
    def find_airline_by_id(self, airline_id):
        airline = self.service.get_airline_by_id(airline_id)
        if airline:
            return airline
        return {"message": "Airline not found"}, 404

    def update_airline(self, airline_id, data):
        self.service.update_airline(airline_id, data)
        return {"message": "Airline updated successfully"}
    
    def get_instances_with_crew_details(self):
        return self.service.get_all_instances_with_crew()
    


# LAB 5 

    def create_airline_proc(self, data):
        try:
            self.service.create_airline_via_proc(data)
            return {"message": "Airline created via Procedure successfully"}, 201
        except Exception as e:
            return {"message": str(e)}, 400

    def assign_crew(self, data):
        try:
            self.service.assign_crew_member(data)
            return {"message": "Crew member assigned successfully via Procedure"}, 201
        except Exception as e:
            return {"message": str(e)}, 400

    def generate_dummy_data(self):
        self.service.create_dummy_aircrafts()
        return {"message": "10 Dummy aircrafts created"}, 201

    def get_max_weight(self):
        val = self.service.get_max_aircraft_weight()
        return {"max_takeoff_weight": val}

    def create_dynamic_tables(self):
        msg = self.service.run_dynamic_cursor()
        return {"message": msg}