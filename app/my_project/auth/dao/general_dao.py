from app.config.db_config import get_db_connection
from app.my_project.auth.domain.models import Airline, Flight, CrewMember

class GeneralDAO:
    def delete_airline(self, airline_id):
        conn = get_db_connection()
        cursor = conn.cursor()
        query = "DELETE FROM airlines WHERE airline_id = %s"
        cursor.execute(query, (airline_id,))
        conn.commit()
        cursor.close()
        conn.close()

    def create_airline(self, name, iata, icao, country):
        conn = get_db_connection()
        cursor = conn.cursor()
        query = "INSERT INTO airlines (name, iata_code, icao_code, country) VALUES (%s, %s, %s, %s)"
        cursor.execute(query, (name, iata, icao, country))
        conn.commit()
        cursor.close()
        conn.close()

    def get_flights_by_airline_name(self, airline_name):
        conn = get_db_connection()
        cursor = conn.cursor()
        query = """
            SELECT f.flight_id, f.flight_number, a.name 
            FROM flights f
            JOIN airlines a ON f.airline_id = a.airline_id
            WHERE a.name = %s
        """
        cursor.execute(query, (airline_name,))
        rows = cursor.fetchall()
        flights = [Flight(row[0], row[1], row[2]) for row in rows]
        cursor.close()
        conn.close()
        return flights

    def get_crew_for_flight_instance(self, instance_id):
        conn = get_db_connection()
        cursor = conn.cursor()
        query = """
            SELECT CONCAT(cm.given_name, ' ', cm.family_name) as full_name, fca.duty_role
            FROM flight_crew_assignments fca
            JOIN crew_members cm ON fca.crew_member_id = cm.crew_member_id
            WHERE fca.instance_id = %s
        """
        cursor.execute(query, (instance_id,))
        rows = cursor.fetchall()
        crew = [CrewMember(row[0], row[1]) for row in rows]
        cursor.close()
        conn.close()
        return crew
        
    def get_all_airlines(self):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT airline_id, name, country FROM airlines")
        rows = cursor.fetchall()
        airlines = [Airline(row[0], row[1], row[2]) for row in rows]
        cursor.close()
        conn.close()
        return airlines