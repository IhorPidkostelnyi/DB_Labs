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
    
    def get_airline_by_id(self, airline_id):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT airline_id, name, country FROM airlines WHERE airline_id = %s", (airline_id,))
        row = cursor.fetchone()
        cursor.close()
        conn.close()
        if row:
            return Airline(row[0], row[1], row[2])
        return None

    def update_airline(self, airline_id, name, country):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("UPDATE airlines SET name = %s, country = %s WHERE airline_id = %s", (name, country, airline_id))
        conn.commit()
        cursor.close()
        conn.close()

    def get_instances_with_crew(self):
        conn = get_db_connection()
        cursor = conn.cursor()
        query = """
            SELECT 
                fi.instance_id, 
                fi.scheduled_departure, 
                fi.status,
                cm.given_name, 
                cm.family_name, 
                cm.role
            FROM flight_instances fi
            LEFT JOIN flight_crew_assignments fca ON fi.instance_id = fca.instance_id
            LEFT JOIN crew_members cm ON fca.crew_member_id = cm.crew_member_id
            ORDER BY fi.instance_id
        """
        cursor.execute(query)
        rows = cursor.fetchall()
        cursor.close()
        conn.close()
        return rows
    
# LAB 5 



    def create_airline_procedure(self, name, iata, icao, country):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.callproc('insert_airline_proc', [name, iata, icao, country])
        conn.commit()
        cursor.close()
        conn.close()


    def assign_crew_procedure(self, instance_id, lastname, role):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.callproc('assign_crew_by_name_proc', [instance_id, lastname, role])
        conn.commit()
        cursor.close()
        conn.close()


    def insert_nonames_procedure(self):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.callproc('insert_nonames_proc')
        conn.commit()
        cursor.close()
        conn.close()

    def get_max_weight_procedure(self):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.callproc('call_max_weight_proc')
        
        result_value = 0
        for result in cursor.stored_results():
            rows = result.fetchall()
            if rows:
                result_value = rows[0][0]

        cursor.close()
        conn.close()
        return result_value

    def dynamic_cursor_procedure(self):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.callproc('dynamic_cursor_copy_proc')
        
        msg = "Tables created"
        for result in cursor.stored_results():
            rows = result.fetchall()
            if rows:
                msg = rows[0][0]

        conn.commit()
        cursor.close()
        conn.close()
        return msg