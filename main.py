from flask import Flask, request, jsonify

app = Flask(__name__)

# Ma'lumotlar bazasi
ma'lumotlar = {
    1: {"ism": "Ali", "yosh": 25},
    2: {"ism": "Vali", "yosh": 30},
    3: {"ism": "Hasan", "yosh": 35}
}

# GET endpointi
@app.route('/ma'lumotlar', methods=['GET'])
def get_ma'lumotlar():
    return jsonify(ma'lumotlar)

# GET endpointi
@app.route('/ma'lumotlar/<int:id>', methods=['GET'])
def get_ma'lumotlar_id(id):
    if id in ma'lumotlar:
        return jsonify(ma'lumotlar[id])
    else:
        return jsonify({"error": "Ma'lumotlar topilmadi"}), 404

# POST endpointi
@app.route('/ma'lumotlar', methods=['POST'])
def post_ma'lumotlar():
    ma'lumot = request.json
    if "ism" in ma'lumot and "yosh" in ma'lumot:
        ma'lumotlar[len(ma'lumotlar) + 1] = ma'lumot
        return jsonify(ma'lumot), 201
    else:
        return jsonify({"error": "Ma'lumotlar to'liq emas"}), 400

# PUT endpointi
@app.route('/ma'lumotlar/<int:id>', methods=['PUT'])
def put_ma'lumotlar_id(id):
    if id in ma'lumotlar:
        ma'lumot = request.json
        if "ism" in ma'lumot and "yosh" in ma'lumot:
            ma'lumotlar[id] = ma'lumot
            return jsonify(ma'lumot)
        else:
            return jsonify({"error": "Ma'lumotlar to'liq emas"}), 400
    else:
        return jsonify({"error": "Ma'lumotlar topilmadi"}), 404

# DELETE endpointi
@app.route('/ma'lumotlar/<int:id>', methods=['DELETE'])
def delete_ma'lumotlar_id(id):
    if id in ma'lumotlar:
        del ma'lumotlar[id]
        return jsonify({"message": "Ma'lumotlar o'chirildi"})
    else:
        return jsonify({"error": "Ma'lumotlar topilmadi"}), 404

if __name__ == '__main__':
    app.run(debug=True)
```

Bu kodda quyidagi endpointlar mavjud:

- GET /ma'lumotlar: Barcha ma'lumotlar qaytaradi
- GET /ma'lumotlar/<int:id>: Id ga mos ma'lumot qaytaradi
- POST /ma'lumotlar: Yangi ma'lumot qo'shadi
- PUT /ma'lumotlar/<int:id>: Id ga mos ma'lumotni yangilaydi
- DELETE /ma'lumotlar/<int:id>: Id ga mos ma'lumotni o'chiradi
