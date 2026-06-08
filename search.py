import os
from dotenv import load_dotenv
from flask import Flask, request, jsonify
from flask_cors import CORS
import requests
load_dotenv()
token= os.getenv("SIGNALHIRE_TOKEN")



app = Flask(__name__)
CORS(app) # Permite que o front-end HTML converse com o Python

SIGNALHIRE_TOKEN = (token)
client=(token)



@app.route('/buscar', methods=['POST'])
def buscar_contato():
                           # 1. Recebe o termo digitado e o tipo vindos do seu JavaScript
    dados_front = request.json
    termo = dados_front.get("termo")
    tipo = dados_front.get("tipo") # 'email' ou 'phone'
    response=requests.post("https://www.signalhire.com/api/v1/candidate/search",
headers={"apikey":token},
json={
 "items":["email_contato"],
"callbackUrl": "https://yourdomain.com/callback"   
})
    print(response.json())
    

    url_api = "https://www.signalhire.com/api/v1/candidate/search" # url da API do sistema externo
    
    # 2. Configura qual robô da Apify chamar dependendo do botão ativo

    
    corpo_requisicao = {
        "search_term": termo
    }
    
    try:
        # 3. Dispara a busca real na API
        resposta = requests.post(url_api, json=corpo_requisicao,
                                 headers={"apikey":token})
        resultado_real = resposta.json()
        

        
        # 4. Devolve o resultado final de volta para o front-end
        return jsonify(resultado_real), 200
        
    except Exception as e:
        return jsonify({"erro": str(e)}), 500

if __name__ == '__main__':
    app.run(port=5000, debug=True)