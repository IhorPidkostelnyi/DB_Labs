from flask import Blueprint, request, jsonify
from app.my_project.auth.controller.general_controller import GeneralController

general_bp = Blueprint('general', __name__)
controller = GeneralController()

@general_bp.route('/airlines', methods=['GET'])
def get_airlines():
    return jsonify(controller.find_all_airlines())

@general_bp.route('/airlines', methods=['POST'])
def create_airline():
    data = request.json
    return jsonify(controller.create_airline(data))

@general_bp.route('/airlines/<int:airline_id>', methods=['DELETE'])
def delete_airline(airline_id):
    return jsonify(controller.delete_airline(airline_id))

@general_bp.route('/flights/<string:airline_name>', methods=['GET'])
def get_flights_by_airline(airline_name):
    return jsonify(controller.find_flights_by_airline(airline_name))

@general_bp.route('/instances/<int:instance_id>/crew', methods=['GET'])
def get_crew_by_instance(instance_id):
    return jsonify(controller.find_crew_by_instance(instance_id))

@general_bp.route('/airlines/<int:airline_id>', methods=['GET'])
def get_airline_by_id(airline_id):
    result = controller.find_airline_by_id(airline_id)
    if isinstance(result, tuple):
        return jsonify(result[0]), result[1]
    return jsonify(result)

@general_bp.route('/airlines/<int:airline_id>', methods=['PUT'])
def update_airline(airline_id):
    data = request.json
    return jsonify(controller.update_airline(airline_id, data))

@general_bp.route('/instances/details', methods=['GET'])
def get_instances_details():
    return jsonify(controller.get_instances_with_crew_details())

# LAB 5

@general_bp.route('/airlines/proc', methods=['POST'])
def create_airline_proc():
    data = request.json
    return jsonify(controller.create_airline_proc(data))

@general_bp.route('/crew/assign', methods=['POST'])
def assign_crew():
    data = request.json
    return jsonify(controller.assign_crew(data))

@general_bp.route('/aircrafts/dummy', methods=['POST'])
def create_dummy():
    return jsonify(controller.generate_dummy_data())

@general_bp.route('/aircrafts/max-weight', methods=['GET'])
def get_max_weight():
    return jsonify(controller.get_max_weight())

@general_bp.route('/admin/dynamic-tables', methods=['POST'])
def run_dynamic_tables():
    return jsonify(controller.create_dynamic_tables())