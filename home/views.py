from django.shortcuts import render
from django.http import JsonResponse
from groq import Groq
import os
import json

client=Groq(api_key=os.getenv("GROQ_API_KEY"))
# Create your views here.

def chatbot_view(request):
    if request.method=="POST":
        user_message=request.POST.get("user_message","")
        if user_message:
            print("user: "+user_message)
        response=client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role":"user","content":user_message}
            ]
        )
        bot_reply=response.choices[0].message.content
        return JsonResponse({"reply": bot_reply})
    return render(request,"webfile.html")

