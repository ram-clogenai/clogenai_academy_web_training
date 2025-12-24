"""
Week 8: Views for AI Features

This module contains Django views for AI-powered features:
- Chatbot
- Text Summarizer
- Question & Answer
- Text Rewriter
- Prompt Playground

Each view demonstrates proper error handling, input validation,
and integration with the AI service.
"""

import logging
import time
from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.contrib import messages

from .forms import (
    ChatForm,
    SummarizerForm,
    QAForm,
    RewriterForm,
    PromptPlaygroundForm
)
from .ai_service import AIService, get_ai_service
from .validators import InputValidator, validate_ai_response, get_fallback_response
from .prompts import get_chatbot_prompt
from .models import ChatHistory, AIUsageLog

# Configure logging
logger = logging.getLogger(__name__)


def home(request):
    """
    Week 8 home page - overview of AI features.
    """
    # Check if AI service is configured
    ai_service = get_ai_service()
    is_configured = ai_service.is_configured()
    
    context = {
        'page_title': 'Week 8: AI Features in Web Apps',
        'is_ai_configured': is_configured,
        'features': [
            {
                'name': 'Chatbot',
                'description': 'Have a conversation with an AI assistant',
                'url': 'week_eight:chatbot',
                'icon': '💬'
            },
            {
                'name': 'Summarizer',
                'description': 'Get concise summaries of long text',
                'url': 'week_eight:summarizer',
                'icon': '📝'
            },
            {
                'name': 'Q&A',
                'description': 'Ask questions and get intelligent answers',
                'url': 'week_eight:qa',
                'icon': '❓'
            },
            {
                'name': 'Rewriter',
                'description': 'Rewrite text in different styles',
                'url': 'week_eight:rewriter',
                'icon': '✏️'
            },
            {
                'name': 'Prompt Playground',
                'description': 'Experiment with custom prompts',
                'url': 'week_eight:playground',
                'icon': '🧪'
            },
        ]
    }
    return render(request, 'week_eight/home.html', context)


def chatbot(request):
    """
    Chatbot view - conversational AI interface.
    
    Handles both GET (display form) and POST (process message) requests.
    """
    ai_response = None
    user_message = None
    response_time = None
    
    if request.method == 'POST':
        form = ChatForm(request.POST)
        
        if form.is_valid():
            user_message = form.cleaned_data['message']
            persona = form.cleaned_data.get('persona', 'helpful')
            
            # Validate input
            validator = InputValidator()
            is_valid, error, sanitized_message = validator.validate(user_message, 'chat_message')
            
            if not is_valid:
                messages.error(request, error)
            else:
                # Get AI response
                ai_service = get_ai_service()
                
                if not ai_service.is_configured():
                    messages.warning(
                        request, 
                        "AI service is not configured. Please set your OPENAI_API_KEY environment variable."
                    )
                    ai_response = get_fallback_response('api_error')
                else:
                    # Get prompt based on persona
                    system_prompt, _ = get_chatbot_prompt(sanitized_message, persona)
                    
                    # Call AI service
                    start_time = time.time()
                    response = ai_service.chat(
                        message=sanitized_message,
                        system_prompt=system_prompt
                    )
                    response_time = int((time.time() - start_time) * 1000)
                    
                    if response.success:
                        # Validate AI response
                        is_valid, processed_response = validate_ai_response(response.content)
                        if is_valid:
                            ai_response = processed_response
                            
                            # Optionally save to history
                            if request.user.is_authenticated:
                                ChatHistory.objects.create(
                                    user=request.user,
                                    user_message=sanitized_message,
                                    ai_response=ai_response
                                )
                            
                            # Log usage (without sensitive data)
                            AIUsageLog.objects.create(
                                user=request.user if request.user.is_authenticated else None,
                                endpoint='chat',
                                status='success',
                                tokens_used=response.tokens_used,
                                response_time_ms=response.response_time_ms
                            )
                        else:
                            ai_response = processed_response
                            messages.warning(request, "AI response validation issue.")
                    else:
                        ai_response = get_fallback_response('api_error')
                        messages.error(request, f"AI service error: {response.error}")
                        
                        # Log error
                        AIUsageLog.objects.create(
                            user=request.user if request.user.is_authenticated else None,
                            endpoint='chat',
                            status='error',
                            error_message=response.error[:500],  # Truncate for safety
                            response_time_ms=response.response_time_ms
                        )
    else:
        form = ChatForm()
    
    context = {
        'page_title': 'AI Chatbot',
        'form': form,
        'ai_response': ai_response,
        'user_message': user_message,
        'response_time': response_time,
    }
    return render(request, 'week_eight/chatbot.html', context)


def summarizer(request):
    """
    Text summarization view.
    """
    ai_response = None
    original_text = None
    summary_style = None
    response_time = None
    
    if request.method == 'POST':
        form = SummarizerForm(request.POST)
        
        if form.is_valid():
            original_text = form.cleaned_data['text']
            summary_style = form.cleaned_data['style']
            max_length = form.cleaned_data['max_length']
            
            # Validate input
            validator = InputValidator()
            is_valid, error, sanitized_text = validator.validate(original_text, 'summarize_text')
            
            if not is_valid:
                messages.error(request, error)
            else:
                ai_service = get_ai_service()
                
                if not ai_service.is_configured():
                    messages.warning(request, "AI service is not configured.")
                    ai_response = get_fallback_response('api_error')
                else:
                    from .prompts import get_summarize_prompt
                    system_prompt, user_prompt = get_summarize_prompt(
                        sanitized_text, 
                        max_length, 
                        summary_style
                    )
                    
                    response = ai_service.chat(user_prompt, system_prompt=system_prompt)
                    response_time = response.response_time_ms
                    
                    if response.success:
                        is_valid, processed = validate_ai_response(response.content)
                        ai_response = processed
                        
                        AIUsageLog.objects.create(
                            user=request.user if request.user.is_authenticated else None,
                            endpoint='summarize',
                            status='success' if is_valid else 'error',
                            tokens_used=response.tokens_used,
                            response_time_ms=response.response_time_ms
                        )
                    else:
                        ai_response = get_fallback_response('api_error')
                        messages.error(request, f"Summarization failed: {response.error}")
    else:
        form = SummarizerForm()
    
    context = {
        'page_title': 'Text Summarizer',
        'form': form,
        'ai_response': ai_response,
        'original_text': original_text,
        'summary_style': summary_style,
        'response_time': response_time,
    }
    return render(request, 'week_eight/summarizer.html', context)


def qa(request):
    """
    Question & Answer view.
    """
    ai_response = None
    question = None
    context_provided = None
    response_time = None
    
    if request.method == 'POST':
        form = QAForm(request.POST)
        
        if form.is_valid():
            question = form.cleaned_data['question']
            context_provided = form.cleaned_data.get('context', '')
            
            # Validate input
            validator = InputValidator()
            is_valid, error, sanitized_question = validator.validate(question, 'question')
            
            if not is_valid:
                messages.error(request, error)
            else:
                ai_service = get_ai_service()
                
                if not ai_service.is_configured():
                    messages.warning(request, "AI service is not configured.")
                    ai_response = get_fallback_response('api_error')
                else:
                    response = ai_service.answer_question(
                        question=sanitized_question,
                        context=context_provided if context_provided else None
                    )
                    response_time = response.response_time_ms
                    
                    if response.success:
                        is_valid, processed = validate_ai_response(response.content)
                        ai_response = processed
                        
                        AIUsageLog.objects.create(
                            user=request.user if request.user.is_authenticated else None,
                            endpoint='qa',
                            status='success' if is_valid else 'error',
                            tokens_used=response.tokens_used,
                            response_time_ms=response.response_time_ms
                        )
                    else:
                        ai_response = get_fallback_response('api_error')
                        messages.error(request, f"Q&A failed: {response.error}")
    else:
        form = QAForm()
    
    qa_context = {
        'page_title': 'Question & Answer',
        'form': form,
        'ai_response': ai_response,
        'question': question,
        'context_provided': context_provided,
        'response_time': response_time,
    }
    return render(request, 'week_eight/qa.html', qa_context)


def rewriter(request):
    """
    Text rewriting view.
    """
    ai_response = None
    original_text = None
    target_style = None
    response_time = None
    
    if request.method == 'POST':
        form = RewriterForm(request.POST)
        
        if form.is_valid():
            original_text = form.cleaned_data['text']
            target_style = form.cleaned_data['style']
            
            # Validate input
            validator = InputValidator()
            is_valid, error, sanitized_text = validator.validate(original_text, 'rewrite_text')
            
            if not is_valid:
                messages.error(request, error)
            else:
                ai_service = get_ai_service()
                
                if not ai_service.is_configured():
                    messages.warning(request, "AI service is not configured.")
                    ai_response = get_fallback_response('api_error')
                else:
                    response = ai_service.rewrite(sanitized_text, style=target_style)
                    response_time = response.response_time_ms
                    
                    if response.success:
                        is_valid, processed = validate_ai_response(response.content)
                        ai_response = processed
                        
                        AIUsageLog.objects.create(
                            user=request.user if request.user.is_authenticated else None,
                            endpoint='rewrite',
                            status='success' if is_valid else 'error',
                            tokens_used=response.tokens_used,
                            response_time_ms=response.response_time_ms
                        )
                    else:
                        ai_response = get_fallback_response('api_error')
                        messages.error(request, f"Rewriting failed: {response.error}")
    else:
        form = RewriterForm()
    
    context = {
        'page_title': 'Text Rewriter',
        'form': form,
        'ai_response': ai_response,
        'original_text': original_text,
        'target_style': target_style,
        'response_time': response_time,
    }
    return render(request, 'week_eight/rewriter.html', context)


def playground(request):
    """
    Prompt playground - experiment with custom prompts.
    """
    ai_response = None
    system_prompt_used = None
    user_prompt_used = None
    response_time = None
    tokens_used = None
    
    if request.method == 'POST':
        form = PromptPlaygroundForm(request.POST)
        
        if form.is_valid():
            system_prompt_used = form.cleaned_data.get('system_prompt', '')
            user_prompt_used = form.cleaned_data['user_prompt']
            temperature = form.cleaned_data.get('temperature', 0.7)
            max_tokens = form.cleaned_data.get('max_tokens', 500)
            
            ai_service = get_ai_service()
            
            if not ai_service.is_configured():
                messages.warning(request, "AI service is not configured.")
                ai_response = get_fallback_response('api_error')
            else:
                response = ai_service.chat(
                    message=user_prompt_used,
                    system_prompt=system_prompt_used if system_prompt_used else None,
                    temperature=temperature,
                    max_tokens=max_tokens
                )
                response_time = response.response_time_ms
                tokens_used = response.tokens_used
                
                if response.success:
                    is_valid, processed = validate_ai_response(response.content)
                    ai_response = processed
                else:
                    ai_response = get_fallback_response('api_error')
                    messages.error(request, f"API call failed: {response.error}")
    else:
        form = PromptPlaygroundForm()
    
    context = {
        'page_title': 'Prompt Playground',
        'form': form,
        'ai_response': ai_response,
        'system_prompt_used': system_prompt_used,
        'user_prompt_used': user_prompt_used,
        'response_time': response_time,
        'tokens_used': tokens_used,
    }
    return render(request, 'week_eight/playground.html', context)


def api_status(request):
    """
    Check AI API status - useful for debugging.
    """
    ai_service = get_ai_service()
    
    status = {
        'configured': ai_service.is_configured(),
        'provider': ai_service.provider,
    }
    
    if ai_service.is_configured():
        # Quick test call
        response = ai_service.chat("Say 'OK' if you can hear me.", max_tokens=10)
        status['working'] = response.success
        status['response_time_ms'] = response.response_time_ms
        if not response.success:
            status['error'] = response.error
    
    return JsonResponse(status)


# =============================================================================
# API VIEWS (for AJAX requests)
# =============================================================================

@require_http_methods(["POST"])
def api_chat(request):
    """
    API endpoint for chat - returns JSON response.
    
    This demonstrates building a REST-style endpoint for AI features.
    """
    import json
    
    try:
        data = json.loads(request.body)
        message = data.get('message', '')
        persona = data.get('persona', 'helpful')
    except json.JSONDecodeError:
        return JsonResponse({'error': 'Invalid JSON'}, status=400)
    
    # Validate
    validator = InputValidator()
    is_valid, error, sanitized = validator.validate(message, 'chat_message')
    
    if not is_valid:
        return JsonResponse({'error': error}, status=400)
    
    # Get AI response
    ai_service = get_ai_service()
    
    if not ai_service.is_configured():
        return JsonResponse({
            'error': 'AI service not configured'
        }, status=503)
    
    system_prompt, _ = get_chatbot_prompt(sanitized, persona)
    response = ai_service.chat(sanitized, system_prompt=system_prompt)
    
    if response.success:
        return JsonResponse({
            'success': True,
            'response': response.content,
            'tokens_used': response.tokens_used,
            'response_time_ms': response.response_time_ms
        })
    else:
        return JsonResponse({
            'error': response.error
        }, status=500)


@require_http_methods(["POST"])
def api_summarize(request):
    """
    API endpoint for summarization.
    """
    import json
    
    try:
        data = json.loads(request.body)
        text = data.get('text', '')
        style = data.get('style', 'concise')
        max_length = data.get('max_length', 150)
    except json.JSONDecodeError:
        return JsonResponse({'error': 'Invalid JSON'}, status=400)
    
    # Validate
    validator = InputValidator()
    is_valid, error, sanitized = validator.validate(text, 'summarize_text')
    
    if not is_valid:
        return JsonResponse({'error': error}, status=400)
    
    ai_service = get_ai_service()
    
    if not ai_service.is_configured():
        return JsonResponse({'error': 'AI service not configured'}, status=503)
    
    from .prompts import get_summarize_prompt
    system_prompt, user_prompt = get_summarize_prompt(sanitized, max_length, style)
    response = ai_service.chat(user_prompt, system_prompt=system_prompt)
    
    if response.success:
        return JsonResponse({
            'success': True,
            'summary': response.content,
            'tokens_used': response.tokens_used,
            'response_time_ms': response.response_time_ms
        })
    else:
        return JsonResponse({'error': response.error}, status=500)
