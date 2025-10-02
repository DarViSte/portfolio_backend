import json
from django.http import JsonResponse
from rest_framework.decorators import api_view

@api_view(['POST'])
def chatbot_response(request):
    question = request.data.get('question', '').lower()
    with open('chatbot/responses.json', encoding='utf-8') as f:
        responses = json.load(f)
    for keyword, answer in responses.items():
        if keyword in question:
            return JsonResponse({'answer': answer})
    return JsonResponse({'answer': 'Sorry I do not have answer to this question yet :( Try asking something else!'})