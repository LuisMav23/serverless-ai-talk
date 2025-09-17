import json, os, boto3

client = boto3.client("bedrock-runtime", region_name=os.getenv("AWS_REGION", "us-east-1"))
MODEL_ID = os.getenv("MODEL_ID", "anthropic.claude-3-haiku-20240307-v1:0")

def lambda_handler(event, context):
    try:
        body = json.loads(event.get("body") or "{}")
        user_text = (body.get("message") or "").strip()
        if not user_text:
            return _resp(400, {"error": "message is required"})

        # Converse API call (simple 1-turn chat)
        result = client.converse(
            modelId=MODEL_ID,
            messages=[{"role": "user", "content": [{"text": user_text}]}],
            inferenceConfig={"maxTokens": 300, "temperature": 0.4, "topP": 0.9},
        )
        reply = result["output"]["message"]["content"][0]["text"]
        return _resp(200, {"reply": reply})

    except Exception as e:
        return _resp(500, {"error": str(e)})

def _resp(status, body):
    return {
        "statusCode": status,
        "headers": {
            "Content-Type": "application/json",
            "Access-Control-Allow-Origin": "*",
            "Access-Control-Allow-Headers": "*",
            "Access-Control-Allow-Methods": "POST,OPTIONS",
        },
        "body": json.dumps(body),
    }
