from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    projects = [
        {
            "title": "Fikra AI - Multi-Modal Intelligence Platform",
            "description": "A professional AI chat interface built with Next.js and PostgreSQL. Fikra AI allows seamless interaction with multiple LLMs via a unified routing system. It features a robust model-switching architecture, utilizing Groq (openai/gpt-oss-120b & qwen/qwen3.8-27b) for high-speed text and vision tasks, alongside MagicHour APIs (z-image-turbo & qwen-image-2.1) for generative image creation and editing. The platform includes document generation capabilities and a frictionless onboarding flow, allowing guests to test general text features while gating premium actions like file uploads/downloads behind a secure Google Authentication gate.",
            "link": "https://fikra-ai-nine.vercel.app",
            "image": "fikra.png"
        },
        {
            "title": "Tanzania Forums",
            "description": "A modern, bilingual (Swahili/English) community discussion platform built with Next.js and PostgreSQL. Features categorized forums, verified accounts, fact-checking, and Groq AI-powered moderation and thread summaries. Read-open with Google-only authentication for seamless participation.",
            "link": "http://tanzania-forum.vercel.app",
            "image": "forums.png"
        },
        {
            "title": "AI-POWERED STUDY BUDDY",
            "description":"Students waste hours trying to understand dense textbook content. In this platform user paste notes AI breaks it down into simple explanations ,generates quiz questions to test undestanding and create flashcards automatically",
            "link":"https://ai-powered-study-buddy-olive.vercel.app",
            "image":"buddy.png"
        },
        {
            "title": "Smart Clinic — Medicine Availability & Healthcare Referral Platform",
            "description": "A healthcare platform that helps patients find live medicine availability, locate registered clinics on a map, request appointments, and track referrals. Clinics manage batch-level inventory, expiry risk, stock alerts, and unmet demand from one owner console, so shelf truth and patient access stay connected in real time.",
            "link": "https://smart-clinc.free.je",
            "image": "clinic.png"
        },


        {
            "title": "AI POWERED WEATHER APPLICATIONS",
            "description": "Real-time forecasts, alerts & AI insights for all 31 regions. Built with Next.js, Leaflet, Open-Meteo, OpenWeather & Groq. Supports English & Kiswahili. Clean bento UI, dark mode, and practical guidance for daily life, travel and farming.",
            "link": "https://weathertz.netlify.app",
            "image": "anga.png"
        },
        {
            "title": "Online Drafts — 10×10 International",
            "description": "A premium, mobile-first International Draughts arena with real-time multiplayer, CSS 3D board, challenge codes, bot opponents, majority capture and live clocks. Built for fast play on phones and reliable matches even with light connectivity.",
            "link": "https://agent-6ad788d08bf621689--unrivaled-mousse-762e09.netlify.app",
            "image": "drafts.png"
        },
        

        {
            "title": "MUSICS LIBRARY",
            "description": "A platforms where users can play or download songs of different categories",
            "link": "https://kwetu-media.kesug.com",
            "image": "music.png"
        },
        
        {
            "title": "Smart Tour Guide with AI Assistance",
            "description": "An AI-powered Progressive Web App that helps tourists explore Tanzania with real-time GPS navigation, landmark recognition, and an intelligent travel chatbot. The system combines offline map support, weather and pricing insights, and an AI-moderated community forum into one platform, designed for reliable use even in remote areas with limited connectivity.",
            "link": "https://smart-tourism.gt.tc",
            "image": "tour.png"
        },
        {
            "title": "English Teacher Bot",
            "description": "A bot that can help you to learn English with interactive text to sound mode, created by using php,groq models, and AJAX.",
            "link": "https://english-teach.kesug.com",
            "image": "english.png"
        },
        {
            "title": "NewsPulse — Real-time News Aggregator",
            "description": "A clean, modern 2026 news app with live headlines, category browsing, keyword search, dark mode and responsive card layout. Powered by Currents API with production-ready free tier support. Built with Flask and Tailwind for fast reading on any device.",
            "link": "https://news-application-six-eta.vercel.app",
            "image": "news.png"
        },
        {
            "title": "Universal POS — Point of Sale for Tanzanian Businesses",
            "description": "A full-stack Point of Sale platform built for shops across Tanzania, with fast selling, inventory and stock control, customer debts (madeni), multi-payment checkout including SonicPesa mobile money, role-based access, daily closing, and business reports. Designed for supermarkets, pharmacies, hardware stores, and minimarkets.",
            "link": "https://pos-system-rouge-nu.vercel.app",
            "image": "universal-pos.jpg"
        },
        {
            "title": "Inventory Management System",
            "description": "Developed a business dashboard for tracking inventory, sales, and stock movement using Next.js and PSQL.",
            "link": "https://inventorrry.netlify.app",
            "image": "inv.png"
        },
        {
            "title": "BOQ-CAD Tanzania",
            "description": "Professional Web-Based Architectural Plan Drawing & Construction Cost Estimator Built with pure PHP, MySQL, HTML, CSS, JavaScript, AJAX, Fabric.js, Tailwind CSS, Bootstrap 5 and MySQL.",
            "link": "https://artzone.page.gd",
            "image": "boq-cad.jpg"
        },
        {
            "title": "careBot",
            "description": "CareBot is a doctor-assisted medical chatbot built with Python, Flask, Tailwind CSS, Bootstrap, and the Groq API. It is designed to provide general health guidance, basic symptom support, and safe over-the-counter (OTC) suggestions while reinforcing that it is not a replacement for professional medical care.",
            "link": "https://carebot-blue.vercel.app",
            "image": "care.png"
        }
    ]

    skills = [
        "Python", "Flask", "PHP", "JavaScript", "HTML5", "CSS3",
        "Bootstrap", "Tailwind CSS", "PSQL/MySQL", "REST APIs", "Git/GitHub",
        "UI/UX", "Responsive Design", "Problem Solving"
    ]

    return render_template("index.html", projects=projects, skills=skills)

if __name__ == "__main__":
    app.run(debug=True)
