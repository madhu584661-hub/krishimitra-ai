from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json

def home(request):
    return render(request, 'core/index.html')

@csrf_exempt
def diagnose(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        language = data.get('language', 'Hindi')
        return JsonResponse({
            'diagnosis': 'Bacterial Leaf Blight',
            'remedy': 'Spray copper oxychloride (2g/L) for 3 days. Avoid overhead watering.',
            'shop': 'Nearest agri store: Kisaan Seva Kendra, 0.5km away',
            'language': language
        })
    return JsonResponse({'error': 'POST only'}, status=405)