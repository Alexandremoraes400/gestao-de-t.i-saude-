from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Banco de Dados - Unidades de Saúde (Embu-Guaçu)
unidades_eg = [
    {"nome": "Secretaria Municipal de Saúde", "tipo": "Administrativo", "status": "Online"},
    {"nome": "AME - Especialidades", "tipo": "Ambulatório", "status": "Online"},
    {"nome": "CAPS", "tipo": "Saúde Mental", "status": "Online"},
    {"nome": "CER", "tipo": "Reabilitação", "status": "Online"},
    {"nome": "Farmácia Central", "tipo": "Distribuição", "status": "Online"},
    {"nome": "SAMU", "tipo": "Urgência", "status": "Online"},
    {"nome": "UPA 24h - Cipó", "tipo": "Pronto Atendimento", "status": "Online"},
    {"nome": "UMS - Unidade Mista", "tipo": "Saúde", "status": "Online"},
    {"nome": "USF Campestre", "tipo": "Atenção Básica", "status": "Online"},
    {"nome": "USF Centro II", "tipo": "Atenção Básica", "status": "Online"},
    {"nome": "USF Flórida", "tipo": "Atenção Básica", "status": "Online"},
    {"nome": "USF Lagoa Grande", "tipo": "Atenção Básica", "status": "Online"},
    {"nome": "USF Paulo Maneta", "tipo": "Atenção Básica", "status": "Online"},
    {"nome": "USF Penteado", "tipo": "Atenção Básica", "status": "Online"},
    {"nome": "USF JD Progresso", "tipo": "Atenção Básica", "status": "Online"},
    {"nome": "USF Recreio", "tipo": "Atenção Básica", "status": "Online"},
    {"nome": "USF Sapateiro", "tipo": "Atenção Básica", "status": "Online"},
    {"nome": "USF Val Flor", "tipo": "Atenção Básica", "status": "Online"},
    {"nome": "Zoonoses", "tipo": "Vigilância", "status": "Online"}
]

# Banco de Dados - Vacinas SUS
vacinas_sus = [
    {"vacina": "BCG", "publico": "Recém-nascidos", "estoque": "92%", "cor": "emerald"},
    {"vacina": "Pentavalente", "publico": "Crianças", "estoque": "65%", "cor": "yellow"},
    {"vacina": "VIP (Poliomielite)", "publico": "Crianças", "estoque": "70%", "cor": "emerald"},
    {"vacina": "Tríplice Viral", "publico": "Geral", "estoque": "30%", "cor": "red"},
    {"vacina": "HPV", "publico": "9 a 14 anos", "estoque": "22%", "cor": "red"},
    {"vacina": "Influenza", "publico": "Prioritário", "estoque": "98%", "cor": "emerald"},
    {"vacina": "COVID-19", "publico": "Geral", "estoque": "50%", "cor": "yellow"},
    {"vacina": "Dengue", "publico": "10 a 14 anos", "estoque": "15%", "cor": "red"}
]

@app.route('/api/ubs', methods=['GET'])
def listar_unidades():
    return jsonify(unidades_eg)

@app.route('/api/vacinacao', methods=['GET'])
def listar_vacinas():
    return jsonify(vacinas_sus)

if __name__ == '__main__':
    print("🚀 Sistema Integrado de Saúde Ativo - Embu-Guaçu")
    app.run(debug=True, port=5000)