# Esingda bo'lsa, tepada OYINCHI_XOTIRASI = {} bor edi

@app.route('/ochirish', methods=['POST'])
def ochirish():
    data = request.json
    player_id = str(data.get('playerId', ''))
    
    # Agar o'yinchi xotirada bo'lsa, uni butunlay o'chiramiz
    if player_id in OYINCHI_XOTIRASI:
        del OYINCHI_XOTIRASI[player_id]
        return jsonify({"success": True, "message": f"{player_id} RAM xotiradan tozalandi."})
    
    return jsonify({"success": False, "message": "O'yinchi topilmadi."})