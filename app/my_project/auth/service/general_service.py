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
    
    def get_airline_by_id(self, airline_id):
        airline = self.dao.get_airline_by_id(airline_id)
        if airline:
            return airline.to_dict()
        return None

    def update_airline(self, airline_id, data):
        self.dao.update_airline(airline_id, data['name'], data['country'])
    
    def get_all_instances_with_crew(self):
        rows = self.dao.get_instances_with_crew()
        results = {}

        for row in rows:
            inst_id = row[0]
            departure = row[1]
            status = row[2]
            name = row[3]
            surname = row[4]
            role = row[5]

            if inst_id not in results:
                results[inst_id] = {
                    "instance_id": inst_id,
                    "scheduled_departure": str(departure) if departure else None,
                    "status": status,
                    "crew": []
                }
            
            if name:
                crew_member = {
                    "full_name": f"{name} {surname}",
                    "role": role
                }
                results[inst_id]["crew"].append(crew_member)

        return list(results.values())
    

    # LAB 5 
    
    def create_airline_via_proc(self, data):
        self.dao.create_airline_procedure(data['name'], data.get('iata'), data.get('icao'), data['country'])

    def assign_crew_member(self, data):
        self.dao.assign_crew_procedure(data['instance_id'], data['lastname'], data['role'])

    def create_dummy_aircrafts(self):
        self.dao.insert_nonames_procedure()

    def get_max_aircraft_weight(self):
        return self.dao.get_max_weight_procedure()

    def run_dynamic_cursor(self):
        return self.dao.dynamic_cursor_procedure()