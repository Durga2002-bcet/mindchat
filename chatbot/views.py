import json
import uuid
from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from django.conf import settings
from openai import OpenAI

from .models import ChatSession, Message

client = OpenAI(api_key=settings.OPENAI_API_KEY)

SYSTEM_PROMPT = """You are a helpful, friendly, and intelligent AI assistant. 
You have memory of the entire conversation and can refer back to earlier messages.
Be concise but thorough. Use markdown formatting when appropriate (code blocks, lists, bold).
If asked who built you, say you are built by Durga Prasanna Mohanty as a portfolio project."""


def index(request):
    """Main chat page - creates or loads a session"""
    sessions = ChatSession.objects.all()[:10]
    return render(request, 'chatbot/index.html', {'sessions': sessions})


def new_session(request):
    """Create a new chat session"""
    session_id = str(uuid.uuid4())
    session = ChatSession.objects.create(session_id=session_id, title='New Chat')
    return JsonResponse({
        'session_id': session.session_id,
        'title': session.title
    })


def get_session_messages(request, session_id):
    """Fetch all messages for a session"""
    session = get_object_or_404(ChatSession, session_id=session_id)
    messages = session.messages.exclude(role='system').values('role', 'content', 'created_at')
    return JsonResponse({
        'session_id': session_id,
        'title': session.title,
        'messages': list(messages)
    })


def get_all_sessions(request):
    """Return all sessions for sidebar"""
    sessions = ChatSession.objects.all()[:20]
    data = [{'session_id': s.session_id, 'title': s.title, 'updated_at': s.updated_at.strftime('%b %d')} for s in sessions]
    return JsonResponse({'sessions': data})


@csrf_exempt
@require_http_methods(["POST"])
def send_message(request):
    """
    Main endpoint — receives user message, builds full conversation history
    (memory), sends to OpenAI, stores response, returns it.
    """
    try:
        body = json.loads(request.body)
        user_message = body.get('message', '').strip()
        session_id = body.get('session_id', '')

        if not user_message:
            return JsonResponse({'error': 'Message cannot be empty'}, status=400)

        # Get or create session
        if session_id:
            session, _ = ChatSession.objects.get_or_create(
                session_id=session_id,
                defaults={'title': 'New Chat'}
            )
        else:
            session_id = str(uuid.uuid4())
            session = ChatSession.objects.create(session_id=session_id, title='New Chat')

        # Save user message to DB
        Message.objects.create(session=session, role='user', content=user_message)

        # ── MEMORY: Build full conversation history ──
        history = session.messages.all()
        messages_for_api = [{"role": "system", "content": SYSTEM_PROMPT}]
        for msg in history:
            messages_for_api.append({"role": msg.role, "content": msg.content})

        # ── Call OpenAI LLM API ──
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=messages_for_api,
            max_tokens=1000,
            temperature=0.7,
        )

        assistant_reply = response.choices[0].message.content

        # Save assistant reply to DB
        Message.objects.create(session=session, role='assistant', content=assistant_reply)

        # Auto-generate session title from first message
        if session.title == 'New Chat' and session.messages.count() <= 2:
            title = user_message[:40] + ('...' if len(user_message) > 40 else '')
            session.title = title
            session.save()

        return JsonResponse({
            'reply': assistant_reply,
            'session_id': session.session_id,
            'session_title': session.title,
        })

    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)


@csrf_exempt
@require_http_methods(["DELETE"])
def delete_session(request, session_id):
    """Delete a chat session and all its messages"""
    session = get_object_or_404(ChatSession, session_id=session_id)
    session.delete()
    return JsonResponse({'success': True})
