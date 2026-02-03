from flask import Flask, request, jsonify
from flask_cors import CORS
from DatabaseWrapper import DatabaseWrapper

app = Flask(__name__)
CORS(app)
db = DatabaseWrapper()

# Inizializzazione DB
db.init_db()

@app.route('/deliveries', methods=['GET'])
def get_deliveries():
    # Chiama il wrapper per i dati
    res = db.get_all_deliveries()
    return jsonify(res), 200

@app.route('/deliveries', methods=['POST'])
def create_delivery():
    data = request.json
    # Validazione base campi obbligatori
    required = ['tracking_code', 'recipient', 'address', 'timeslot']
    if not data or not all(k in data for k in required):
        return jsonify({"error": "Dati incompleti"}), 400
    
    if db.add_delivery(data):
        return jsonify({"msg": "ok"}), 201
    return jsonify({"error": "Codice tracking già esistente o errore DB"}), 409

@app.route('/deliveries/<int:id>/status', methods=['PUT'])
def change_status(id):
    data = request.json
    new_status = data.get('status')
    
    if new_status not in ['READY', 'OUT_FOR_DELIVERY', 'DELIVERED', 'FAILED']:
        return jsonify({"error": "Stato non valido"}), 400
        
    if db.update_status(id, new_status):
        return jsonify({"msg": "Stato aggiornato"}), 200
    return jsonify({"error": "Consegna non trovata"}), 404

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
