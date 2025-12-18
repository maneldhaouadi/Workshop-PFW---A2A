from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt
from .agent_config import AGENT_CARD
import json
import time


import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    print("⚠️ Clé GEMINI manquante")

genai.configure(api_key=api_key)
model = genai.GenerativeModel("gemini-2.5-flash")

@require_http_methods(["GET"])
def get_agent_card(request):
    return JsonResponse(AGENT_CARD)

@csrf_exempt
@require_http_methods(["POST"])
def handle_task(request):
    try:
        data = json.loads(request.body)
        payload = data.get("payload", {})
        content = payload.get("content")
        task_id = data.get("task_id")
        sender_id = data.get("sender_agent_id")

        if not content:
            return JsonResponse({"error": "Champ 'content' manquant"}, status=400)

        prompt = f"Résume en français de manière concise : {content}"

        try:
            response_ai = model.generate_content(prompt)
            summary = response_ai.text
        except Exception as e:
            return JsonResponse({"error": f"Erreur Gemini : {str(e)}"}, status=500)

        return JsonResponse({
            "task_id": task_id,
            "status": "completed",
            "result": summary,
            "metadata": {
                "processor": "Gemini-2.5-Flash",
                "original_length": len(content)
            }
        })

    except json.JSONDecodeError:
        return JsonResponse({"error": "JSON invalide"}, status=400)
    except Exception as e:
        return JsonResponse({"error": f"Erreur serveur: {str(e)}"}, status=500)