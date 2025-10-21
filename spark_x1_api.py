import requests
import datetime
import hmac
import base64
import hashlib
import json
import argparse

API_KEY = "lKiMtHQMnpfvixcywZBG"
API_SECRET = "MqrqedrPNyiIvyDnpwnw"
API_URL = "https://spark-api-open.xf-yun.com/v2/chat/completions"

def generate_auth_headers():
    date = datetime.datetime.utcnow().strftime("%a, %d %b %Y %H:%M:%S GMT")
    host = "spark-api-open.xf-yun.com"
    request_line = "POST /v2/chat/completions HTTP/1.1"
    signature_origin = f"host: {host}\ndate: {date}\n{request_line}"
    
    signature = hmac.new(
        API_SECRET.encode('utf-8'),
        signature_origin.encode('utf-8'),
        digestmod=hashlib.sha256
    ).digest()
    signature = base64.b64encode(signature).decode('utf-8')
    
    authorization_origin = f'api_key="{API_KEY}", algorithm="hmac-sha256", headers="host date request-line", signature="{signature}"'
    authorization = base64.b64encode(authorization_origin.encode('utf-8')).decode('utf-8')
    
    return {
        "Content-Type": "application/json",
        "Authorization": authorization,
        "Date": date,
        "Host": host
    }

def call_spark_x1(messages, temperature=0.7, max_tokens=2048):
    headers = generate_auth_headers()
    payload = {
        "model": "x1",
        "messages": messages,
        "temperature": temperature,
        "max_tokens": max_tokens
    }
    
    response = requests.post(API_URL, headers=headers, json=payload)
    if response.status_code == 200:
        return response.json()
    else:
        return {"error": f"请求失败，状态码{response.status_code}", "detail": response.text}

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--messages", required=True, help="聊天消息JSON字符串")
    args = parser.parse_args()
    
    try:
        messages = json.loads(args.messages)
        result = call_spark_x1(messages)
        print(json.dumps(result, indent=2, ensure_ascii=False))
    except json.JSONDecodeError as e:
        print(json.dumps({"error": "消息格式解析失败", "detail": str(e)}))
