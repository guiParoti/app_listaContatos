from flask import Flask, request, jsonify
from flask_cors import CORS
import database

app = Flask(__name__)

CORS(app, resources={r"/*": {"origins": "http://localhost:5173"}}, methods=["GET",
"POST", "DELETE", "OPTIONS"])

# Método para retornar todos os contatos
@app.route('/contacts', methods=['GET'])
def get_contacts():
    return jsonify({'contacts': database.get_all_contacts()}), 200
#----------------------------------------------------------------------------------------------------
# Método para atualizar um contato
@app.route('/contacts/<email>', methods=['PUT'])
def update_contact(email):
    data = request.get_json()
    updated_contact = database.update_contact(email, data)
    
    if not updated_contact:
        return jsonify({'error': 'Contact not found'}), 404
    
    return jsonify({'message': 'Contact updated successfully', 'contact': updated_contact}), 200

# Rotas PUT e DELETE seguem a mesma lógica, usando database.py
#----------------------------------------------------------------------------------------------------
# Método para excluir um contato específico
@app.route('/contacts/<email>', methods=['DELETE'])
def delete_contact(email):
    deleted_contact = database.delete_contact(email)
    if not deleted_contact:
        return jsonify({'error': 'Contact not found'}), 404
    return jsonify({'message': 'Contact deleted successfully'}), 200

# (continua nos próximos slides)
#----------------------------------------------------------------------------------------------------
if __name__ == '__main__':
    app.run(debug=True)