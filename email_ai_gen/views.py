from django.shortcuts import render, redirect
from django.contrib import messages
from google import genai
import os
import json
from dotenv import load_dotenv
load_dotenv()  # this must run before os.environ.get()

client = genai.Client(api_key=os.environ.get('GEMINI_API_KEY'))


def index(req):
    return render(req, 'home.html')


def email_form(req):
    return render(req, 'email_form.html')


def result(req):
    if req.method == 'POST':
        name = req.POST.get('name')
        message = req.POST.get('message')
        etype = req.POST.get('email_type')

        prompt = f'''
        You are an expert Customer Support AI Assistant.

        Analyze the customer issue and generate a professional customer support email.

        Customer Name: {name}
        Email Type: {etype}
        Customer Issue: {message}

        Return ONLY valid JSON (no markdown fences, no extra text) in exactly this format:
        {{
            "priority": "High/Medium/Low",
            "reason": "explanation",
            "next_action": "recommended action",
            "subject": "email subject line",
            "body": "full professional email body"
        }}
        '''

        try:
            response = client.models.generate_content(
                model='gemini-flash-latest',
                contents=prompt,
            )
        except Exception as e:
            print(e)
            messages.error(req, "AI service temporarily unavailable. Please try again later.")
            return redirect('email')

        try:
            clean_text = response.text.strip()
            clean_text = clean_text.replace('```json', '').replace('```', '').strip()
            result = json.loads(clean_text)
        except Exception as e:
            print('Json error:', e)
            print('Response:', response.text)
            messages.error(req, 'Failed to parse AI response.')
            return redirect('email')

        context = {
            'cname': name,
            'cissue': message,
            'etype': etype,
            'priority': result['priority'],
            'reason': result['reason'],
            'next_action': result['next_action'],
            'subject': result['subject'],
            'body': result['body'],
        }
        messages.success(req, 'Email generated successfully')
    return render(req, 'result.html', context)