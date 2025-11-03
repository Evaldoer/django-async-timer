from django.shortcuts import render

# Create your views here.
import asyncio
from django.http import JsonResponse

async def async_timer_view(request):
    for i in range(5):
        print(f"Contando: {i + 1}")
        await asyncio.sleep(1)
    return JsonResponse({"mensagem": "Contador finalizado!"})