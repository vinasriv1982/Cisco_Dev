from flask import Flask, render_template, request, jsonify
app = Flask(__name__)
from Class.car import Car


@app.route('/api', methods=['GET'])
def get_data():
    return jsonify({'message': 'Hello, World!'})
@app.route('/api/car', methods=['POST'])
def create_car():
    data = request.json
    try:
        make = data['make']
        model = data['model']
        year = data['year']
        if not make or not model or not year:
            return jsonify({'message': 'Missing required fields'}), 400
        car = Car(make, model, year)
        return jsonify({'message': 'Car created successfully', 'car': car.to_dict()})
    except Exception as e:
        return jsonify({'message': 'Error creating car', 'error': str(e)}), 500
if __name__ == '__main__':
    app.run(debug=True)