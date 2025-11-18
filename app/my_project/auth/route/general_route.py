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