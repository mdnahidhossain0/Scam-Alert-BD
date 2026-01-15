from django.shortcuts import redirect, render
from .models import  *
import requests
from django.http import JsonResponse
from django_ratelimit.decorators import ratelimit
from .models import ScanHistory
import os, requests, openai
from django.shortcuts import render
from .models import ScanHistory
import requests
from django.conf import settings
from openai import OpenAI
from .models import ScanHistory
openai.api_key = os.getenv("OPENAI_API_KEY")
VT_KEY = os.getenv("VT_API_KEY")
IPQS_KEY = os.getenv("IPQS_API_KEY")

from openai import OpenAI

def home(request):
    scams = ScamReport.objects.order_by('-created_at')[:9]
    return render(request, 'home.html', {'scams': scams})


def categories(request):
    categories = ScamCategory.objects.all()
    return render(request, 'categories.html', {'categories': categories})

def report_scam(request):
    categories = ScamCategory.objects.all()

    if request.method == 'POST':
        category = request.POST.get('category')
        platform = request.POST.get('platform')
        description = request.POST.get('description')
        amount = request.POST.get('amount') or 0

        if category and platform and description:
            ScamReport.objects.create(
                category_id=category,
                platform=platform,
                description=description,
                amount_lost=amount
            )
            return redirect('home')  # important

    return render(request, 'report.html', {'categories': categories})

def stories(request):
    stories = Story.objects.all()
    return render(request, 'stories.html', {'stories': stories})


def checker(request):
    categories = {
        "phishing": [
            "Did you receive a link asking you to log in?",
            "Did the message create fear (account blocked, urgent action)?",
            "Did the link look slightly different from the official site?"
        ],
        "otp": [
            "Did they ask for OTP or PIN?",
            "Did they claim to be customer support?",
            "Did they say your account will be blocked if you don’t act now?"
        ],
        "fake_job": [
            "Did they ask for registration or training fees?",
            "Did they promise high income for easy work?",
            "Did they hire you without a proper interview?"
        ],
        "investment": [
            "Did they promise guaranteed or fixed profit?",
            "Did they pressure you to invest quickly?",
            "Did they avoid explaining risks or company details?"
        ],
        "marketplace": [
            "Did the buyer/seller refuse video call or meeting?",
            "Did they send a payment screenshot only?",
            "Did they rush you to ship or deliver the product?"
        ],
        "romance": [
            "Did they start a relationship online quickly?",
            "Did they ask for money citing emergencies?",
            "Did they refuse to meet in person or video call?"
        ],
        "lottery": [
            "Did you receive a prize you didn’t enter?",
            "Did they ask you to pay fees or tax to claim?",
            "Did the message create urgency or fear?"
        ],
        "loan_app": [
            "Did the app request access to personal data unnecessarily?",
            "Did it ask for upfront fees?",
            "Did it threaten penalties or blackmail if you don’t comply?"
        ],
        "fake_ecommerce": [
            "Did the website offer huge discounts that seem unrealistic?",
            "Did they ask payment before delivery?",
            "Did the site have poor reviews or no verification?"
        ],
        "tech_support": [
            "Did they claim your device has a virus or malware?",
            "Did they ask you to install software or share access?",
            "Did they request payment to fix the issue?"
        ]
    }

    selected_category = request.GET.get("category", "phishing")
    questions = categories.get(selected_category, [])
    result = None

    if request.method == "POST":
        selected_category = request.POST.get("category", "phishing")
        questions = categories.get(selected_category, [])
        # Calculate score based on Yes=1, No=0
        score = sum(int(request.POST.get(f"q{i}", 0)) for i in range(len(questions)))

        # Determine risk
        if score >= 2:
            result = "🚨 High Risk Scam"
        elif score == 1:
            result = "⚠️ Suspicious"
        else:
            result = "✅ Likely Safe"

    return render(request, "checker.html", {
        "categories": categories.keys(),
        "selected_category": selected_category,
        "questions": questions,
        "result": result
    })

def external_scan(request):
    result = None
    error = None

    if request.method == "POST":
        url = request.POST.get("url")

        try:
            headers = {"x-apikey": os.getenv("VT_API_KEY")}

            submit = requests.post(
                "https://www.virustotal.com/api/v3/urls",
                headers=headers,
                data={"url": url}
            ).json()

            analysis_id = submit["data"]["id"]

            analysis = requests.get(
                f"https://www.virustotal.com/api/v3/analyses/{analysis_id}",
                headers=headers
            ).json()

            stats = analysis["data"]["attributes"]["stats"]

            if stats["malicious"] > 0:
                result = "🚨 Malicious / Scam Website"
            elif stats["suspicious"] > 0:
                result = "⚠️ Suspicious Website"
            else:
                result = "✅ Clean Website"

        except Exception as e:
            error = "Unable to scan this URL"

    return render(request, "external_scan.html", {
        "result": result,
        "error": error
    })
