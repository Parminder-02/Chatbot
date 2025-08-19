import os
from dotenv import load_dotenv
from groq import Groq  

from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.contrib import auth
from django.contrib.auth.models import User
from .models import Chat
from django.utils import timezone

# Load environment variables
load_dotenv()
groq_api_key = os.getenv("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")

# Initialize Groq client
client = Groq(api_key=groq_api_key)

def ask_groq(message):
    chat_completion = client.chat.completions.create(
        model="llama3-8b-8192",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": message},
        ]
    )
    return chat_completion.choices[0].message.content.strip()

@login_required(login_url='login')
def chatbot(request):
    chats = Chat.objects.filter(user=request.user)

    if request.method == 'POST':
        message = request.POST.get('message')
        response = ask_groq(message)

        Chat.objects.create(
            user=request.user,
            message=message,
            response=response,
            created_at=timezone.now()
        )
        return JsonResponse({'message': message, 'response': response})

    return render(request, 'chatbot.html', {'chats': chats})

def login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = auth.authenticate(request, username=username, password=password)
        if user is not None:
            auth.login(request, user)
            return redirect('chatbot')
        else:
            return render(request, 'login.html', {'error_message': 'Invalid username or password'})
    return render(request, 'login.html')

def register(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password1 = request.POST['password1']
        password2 = request.POST['password2']

        if password1 == password2:
            try:
                user = User.objects.create_user(username=username, email=email, password=password1)
                auth.login(request, user)
                return redirect('chatbot')
            except:
                return render(request, 'register.html', {'error_message': 'Error creating account'})
        else:
            return render(request, 'register.html', {'error_message': 'Passwords do not match'})
    return render(request, 'register.html')

def logout(request):
    auth.logout(request)
    return redirect('login')
