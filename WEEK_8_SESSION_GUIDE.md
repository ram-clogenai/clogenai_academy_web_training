# Week 8: AI Features in Web Apps - Complete Session Guide

## Table of Contents
1. [Overview & Learning Objectives](#overview)
2. [Introduction to AI APIs in Web Development](#section-1)
3. [Setting Up AI Provider Access](#section-2)
4. [Prompt Engineering Fundamentals](#section-3)
5. [Building Django Views for AI Features](#section-4)
6. [Building AI Feature Endpoints](#section-5)
7. [Safety, Validation & Best Practices](#section-6)
8. [Demo Application Structure](#demo-structure)
9. [Running the Demo](#running)
10. [Hands-On Exercises](#exercises)

---

## Overview & Learning Objectives {#overview}

Welcome to Week 8! This week focuses on **AI Features in Web Apps** — extending your Django applications with intelligent, AI-powered capabilities. Modern applications frequently integrate AI for tasks like summarization, content generation, recommendations, and conversational assistants.

### What You'll Build
By the end of this week, you'll have:
- A Django app with AI-powered features
- Chatbot endpoint for conversational AI
- Text summarization feature
- Question & Answer system
- Text rewriting tool
- Prompt engineering playground

### Learning Outcomes
By the end of this week, you'll be able to:
- ✅ Explain how AI APIs integrate into web applications
- ✅ Write structured prompts that yield high-quality responses
- ✅ Send requests to AI providers (OpenAI, Gemini, Anthropic)
- ✅ Build Django views for chatbots, summarizers, and assistants
- ✅ Securely store API keys using environment variables
- ✅ Process and return AI responses via templates
- ✅ Apply safety and validation checks before returning AI output

### Prerequisites
- Completed Weeks 1-7 (Django fundamentals)
- Basic understanding of HTTP requests/responses
- An API key from an AI provider (OpenAI recommended)

---

## Section 1: Introduction to AI APIs in Web Development {#section-1}

### 1.1 What are AI APIs?

**AI APIs** are web services that provide access to artificial intelligence capabilities without requiring you to build and train models yourself.

**Think of it like ordering food:**
- You don't need to know how to cook (train AI models)
- You just place an order (send an API request)
- The restaurant prepares it (AI processes your request)
- You receive your meal (get the AI response)

```
┌─────────────────┐      ┌─────────────────┐      ┌─────────────────┐
│   Your Django   │      │    AI Provider  │      │    AI Models    │
│   Application   │ ───► │   (OpenAI API)  │ ───► │   (GPT-4, etc)  │
│                 │ ◄─── │                 │ ◄─── │                 │
└─────────────────┘      └─────────────────┘      └─────────────────┘
     Request                   Gateway                 Processing
```

### 1.2 Types of AI Features Available via API

| Feature | Description | Use Case |
|---------|-------------|----------|
| **Text Generation** | Create human-like text | Chatbots, content creation |
| **Summarization** | Condense long text | News summaries, report digests |
| **Q&A** | Answer questions | Help desks, knowledge bases |
| **Classification** | Categorize text | Sentiment analysis, spam detection |
| **Translation** | Convert languages | Multi-language support |
| **Code Generation** | Write/explain code | Developer tools |
| **Embeddings** | Convert text to vectors | Semantic search, recommendations |

### 1.3 Leading AI Providers

| Provider | Models | Strengths | Pricing |
|----------|--------|-----------|---------|
| **OpenAI** | GPT-4, GPT-3.5 | Best overall quality, wide adoption | Pay per token |
| **Anthropic** | Claude 3 | Strong reasoning, safety focus | Pay per token |
| **Google** | Gemini | Multimodal, Google integration | Free tier available |
| **Mistral** | Mistral, Mixtral | Open-source friendly, fast | Pay per token |

### 1.4 How AI API Calls Work

**The Request-Response Cycle:**

```python
# 1. You send a request with your prompt
request = {
    "model": "gpt-3.5-turbo",
    "messages": [
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "What is Python?"}
    ],
    "temperature": 0.7,
    "max_tokens": 500
}

# 2. AI processes and returns response
response = {
    "id": "chatcmpl-abc123",
    "choices": [{
        "message": {
            "role": "assistant",
            "content": "Python is a high-level programming language..."
        }
    }],
    "usage": {
        "prompt_tokens": 25,
        "completion_tokens": 150,
        "total_tokens": 175
    }
}
```

**Key Parameters:**
- **model**: Which AI model to use
- **messages**: The conversation history (system + user messages)
- **temperature**: Creativity level (0 = focused, 2 = creative)
- **max_tokens**: Maximum response length

### 1.5 Understanding Tokens

**Tokens** are the units AI models use to process text:
- 1 token ≈ 4 characters in English
- 1 token ≈ 0.75 words
- "Hello, world!" = 4 tokens

**Why tokens matter:**
- API pricing is based on tokens used
- Models have token limits (context window)
- GPT-3.5: 4,096 tokens
- GPT-4: 8,192 to 128,000 tokens

### 1.6 API Architecture in Django

```
┌──────────────────────────────────────────────────────────────┐
│                    Django Application                         │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│  ┌─────────────┐    ┌─────────────┐    ┌─────────────┐      │
│  │   Views     │───►│  AI Service │───►│   Prompts   │      │
│  │ (views.py)  │    │(ai_service) │    │(prompts.py) │      │
│  └─────────────┘    └─────────────┘    └─────────────┘      │
│         │                  │                                 │
│         │                  ▼                                 │
│         │          ┌─────────────┐                          │
│         │          │  Validators │                          │
│         │          │(validators) │                          │
│         │          └─────────────┘                          │
│         ▼                  │                                 │
│  ┌─────────────┐          │                                 │
│  │  Templates  │          │                                 │
│  │   (HTML)    │          ▼                                 │
│  └─────────────┘    ┌─────────────┐                         │
│                     │ External AI │                         │
│                     │     API     │                         │
│                     └─────────────┘                         │
└──────────────────────────────────────────────────────────────┘
```

---

## Section 2: Setting Up AI Provider Access {#section-2}

### 2.1 Getting an OpenAI API Key

**Step 1: Create an OpenAI Account**
1. Go to [platform.openai.com](https://platform.openai.com)
2. Sign up or log in
3. Navigate to API Keys section

**Step 2: Generate API Key**
1. Click "Create new secret key"
2. Give it a name (e.g., "Django Training")
3. Copy the key immediately (you won't see it again!)

**Step 3: Add Credits**
- New accounts get free credits
- Add payment method for continued use
- Set usage limits to control costs

### 2.2 Storing API Keys Securely

**NEVER do this:**
```python
# ❌ WRONG - Never hardcode API keys!
OPENAI_API_KEY = "sk-abc123..."
```

**Always use environment variables:**

**Option 1: Export in Terminal**
```bash
# macOS/Linux
export OPENAI_API_KEY='sk-your-key-here'

# Windows (Command Prompt)
set OPENAI_API_KEY=sk-your-key-here

# Windows (PowerShell)
$env:OPENAI_API_KEY="sk-your-key-here"
```

**Option 2: Create .env File**
```bash
# .env file (add to .gitignore!)
OPENAI_API_KEY=sk-your-key-here
GEMINI_API_KEY=your-gemini-key
ANTHROPIC_API_KEY=your-anthropic-key
```

**Option 3: Using python-dotenv (Optional)**
```python
# Install: pip install python-dotenv
from dotenv import load_dotenv
import os

load_dotenv()  # Load from .env file
api_key = os.getenv('OPENAI_API_KEY')
```

### 2.3 Installing Required Packages

```bash
# Activate virtual environment
source .venv/bin/activate

# Install OpenAI package
pip install openai

# Optional: Other providers
pip install google-generativeai  # For Gemini
pip install anthropic            # For Claude

# Update requirements.txt
pip freeze > requirements.txt
```

### 2.4 Testing Your Setup

**Quick Test Script:**
```python
# test_ai_setup.py - Run outside Django first
import os
from openai import OpenAI

# Check if API key is set
api_key = os.environ.get('OPENAI_API_KEY')
if not api_key:
    print("❌ OPENAI_API_KEY not set!")
    exit(1)

print("✅ API key found")

# Test API call
client = OpenAI(api_key=api_key)

try:
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": "Say 'Hello, Django!' in one line."}],
        max_tokens=20
    )
    print(f"✅ API working: {response.choices[0].message.content}")
except Exception as e:
    print(f"❌ API error: {e}")
```

**Run the test:**
```bash
python test_ai_setup.py
```

### 2.5 Hands-On: AI Provider Setup Demo

**Mini-Project: Verify Your Setup**

1. Get an API key from OpenAI (or another provider)
2. Set it as an environment variable
3. Create and run the test script above
4. Verify you see: `✅ API working: Hello, Django!`

---

## Section 3: Prompt Engineering Fundamentals {#section-3}

### 3.1 Why Prompt Engineering Matters

The **same question** with different prompts yields **different quality** answers:

**Poor Prompt:**
```
Tell me about Python
```
*Result: Generic, unfocused response*

**Good Prompt:**
```
You are an experienced programming instructor.
Explain Python to a beginner who knows basic computer concepts.
Include: what it's used for, why it's popular, and one simple example.
Keep it under 200 words.
```
*Result: Focused, appropriate, well-structured response*

### 3.2 Anatomy of a Good Prompt

A well-structured prompt has these components:

```
┌─────────────────────────────────────────────────────────────┐
│                     PROMPT STRUCTURE                        │
├─────────────────────────────────────────────────────────────┤
│ 1. ROLE      │ "You are a [expert/assistant/writer]..."    │
├──────────────┼──────────────────────────────────────────────┤
│ 2. CONTEXT   │ Background information the AI needs         │
├──────────────┼──────────────────────────────────────────────┤
│ 3. TASK      │ Clear instruction on what to do             │
├──────────────┼──────────────────────────────────────────────┤
│ 4. FORMAT    │ How to structure the output                 │
├──────────────┼──────────────────────────────────────────────┤
│ 5. CONSTRAINTS│ Rules, limits, things to avoid             │
└──────────────┴──────────────────────────────────────────────┘
```

**Example:**
```python
system_prompt = """
[ROLE]
You are a professional technical writer specializing in documentation.

[CONTEXT]  
You help developers write clear README files for their projects.

[TASK]
When given project details, create a well-structured README.

[FORMAT]
Use markdown with sections: Overview, Installation, Usage, Contributing.

[CONSTRAINTS]
- Keep it concise (under 500 words)
- Use simple, clear language
- Include code examples where helpful
"""
```

### 3.3 System Prompt vs User Prompt

**System Prompt:** Sets the AI's behavior and role (hidden from end user)
```python
system_prompt = "You are a helpful coding assistant. Be concise and include code examples."
```

**User Prompt:** The actual question or request
```python
user_prompt = "How do I read a file in Python?"
```

**Together in API call:**
```python
messages = [
    {"role": "system", "content": system_prompt},
    {"role": "user", "content": user_prompt}
]
```

### 3.4 Prompt Patterns

**Pattern 1: Zero-Shot**
No examples, just instructions:
```
Classify this review as positive, negative, or neutral:
"The product arrived late but works great!"
```

**Pattern 2: Few-Shot**
Include examples to guide output:
```
Classify these reviews:
"Amazing quality!" → positive
"Terrible experience" → negative
"It's okay" → neutral

Now classify: "The product arrived late but works great!"
```

**Pattern 3: Chain of Thought**
Ask AI to reason step-by-step:
```
Solve this problem step by step:
If a train travels 60 mph for 2.5 hours, how far does it go?
Show your reasoning before the final answer.
```

**Pattern 4: Instruction + Context**
Provide context for specific tasks:
```
Based on this article:
[Article text here]

Answer: What are the three main points?
```

### 3.5 Common Prompt Types

**Summarization:**
```python
def get_summarize_prompt(text, max_words=100):
    system = """You are an expert summarizer.
    - Capture main points
    - Keep under {max_words} words
    - Use clear, simple language"""
    
    user = f"Summarize this text:\n\n{text}"
    return system, user
```

**Q&A:**
```python
def get_qa_prompt(question, context=None):
    if context:
        system = "Answer based ONLY on the provided context."
        user = f"Context: {context}\n\nQuestion: {question}"
    else:
        system = "Provide accurate, helpful answers."
        user = question
    return system, user
```

**Rewriting:**
```python
def get_rewrite_prompt(text, style):
    styles = {
        "professional": "formal business tone",
        "casual": "friendly, conversational",
        "simple": "easy to understand, plain language"
    }
    system = f"Rewrite text in a {styles[style]}."
    user = f"Rewrite this: {text}"
    return system, user
```

### 3.6 Prompt Storage Pattern

**Create a prompts.py module:**
```python
# week_eight/prompts.py

PROMPTS = {
    "summarize": {
        "system": """You are a professional summarizer.
        Create clear, concise summaries that capture key points.""",
        "user_template": "Summarize this in {max_words} words:\n\n{text}"
    },
    "chatbot": {
        "system": """You are a helpful AI assistant.
        Be friendly, accurate, and concise.""",
        "user_template": "{message}"
    }
}

def get_prompt(prompt_type, **kwargs):
    template = PROMPTS[prompt_type]
    system = template["system"]
    user = template["user_template"].format(**kwargs)
    return system, user
```

### 3.7 Hands-On: Prompt Playground

**Mini-Project: Test Different Prompts**

1. Visit the Prompt Playground at `/week8/playground/`
2. Try these experiments:

**Experiment 1: Temperature Effects**
- Same prompt, temperature 0.1 vs 1.5
- Notice consistency vs creativity tradeoff

**Experiment 2: Role Impact**
- System: "You are a pirate"
- System: "You are a professor"
- Same user question, different styles

**Experiment 3: Format Control**
- Ask for bullet points vs paragraphs
- Request specific length constraints

---

## Section 4: Building Django Views for AI Features {#section-4}

### 4.1 Project Structure

```
week_eight/
├── __init__.py
├── admin.py              # Admin configuration
├── apps.py               # App configuration
├── models.py             # ChatHistory, AIUsageLog
├── views.py              # View functions
├── urls.py               # URL routing
├── forms.py              # Django forms
├── ai_service.py         # AI API wrapper
├── prompts.py            # Prompt templates
├── validators.py         # Input validation
├── migrations/
├── static/
│   └── week_eight/
│       └── css/
│           └── style.css
└── templates/
    └── week_eight/
        ├── base.html
        ├── home.html
        ├── chatbot.html
        ├── summarizer.html
        ├── qa.html
        ├── rewriter.html
        └── playground.html
```

### 4.2 The AI Service Module

**Core concept:** Wrap AI API calls in a service class for reusability:

```python
# ai_service.py
import os
from openai import OpenAI
from dataclasses import dataclass

@dataclass
class AIResponse:
    """Structured response from AI calls."""
    success: bool
    content: str
    error: str = ""
    tokens_used: int = 0
    response_time_ms: int = 0


class AIService:
    """Service for AI API interactions."""
    
    def __init__(self):
        self.api_key = os.environ.get('OPENAI_API_KEY')
        self.client = OpenAI(api_key=self.api_key) if self.api_key else None
    
    def is_configured(self):
        return bool(self.api_key)
    
    def chat(self, message, system_prompt=None, **kwargs):
        """Send a chat message and get response."""
        if not self.is_configured():
            return AIResponse(
                success=False,
                content="",
                error="API key not configured"
            )
        
        messages = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": message})
        
        try:
            response = self.client.chat.completions.create(
                model=kwargs.get('model', 'gpt-3.5-turbo'),
                messages=messages,
                temperature=kwargs.get('temperature', 0.7),
                max_tokens=kwargs.get('max_tokens', 1000),
            )
            
            return AIResponse(
                success=True,
                content=response.choices[0].message.content,
                tokens_used=response.usage.total_tokens
            )
        except Exception as e:
            return AIResponse(
                success=False,
                content="",
                error=str(e)
            )
```

### 4.3 Creating Views

**Basic AI View Pattern:**

```python
# views.py
from django.shortcuts import render
from django.contrib import messages
from .forms import ChatForm
from .ai_service import AIService
from .prompts import get_chatbot_prompt

def chatbot(request):
    ai_response = None
    
    if request.method == 'POST':
        form = ChatForm(request.POST)
        
        if form.is_valid():
            user_message = form.cleaned_data['message']
            
            # Get AI service
            ai_service = AIService()
            
            if not ai_service.is_configured():
                messages.warning(request, "AI service not configured.")
            else:
                # Get prompt
                system_prompt, _ = get_chatbot_prompt(user_message)
                
                # Call AI
                response = ai_service.chat(
                    message=user_message,
                    system_prompt=system_prompt
                )
                
                if response.success:
                    ai_response = response.content
                else:
                    messages.error(request, f"Error: {response.error}")
    else:
        form = ChatForm()
    
    return render(request, 'week_eight/chatbot.html', {
        'form': form,
        'ai_response': ai_response,
    })
```

### 4.4 Creating Forms

```python
# forms.py
from django import forms

class ChatForm(forms.Form):
    message = forms.CharField(
        max_length=2000,
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'rows': 3,
            'placeholder': 'Type your message...'
        }),
        help_text="Enter your message (max 2000 characters)"
    )
    
    def clean_message(self):
        message = self.cleaned_data.get('message', '').strip()
        if not message:
            raise forms.ValidationError("Message cannot be empty.")
        return message
```

### 4.5 URL Configuration

```python
# urls.py
from django.urls import path
from . import views

app_name = 'week_eight'

urlpatterns = [
    path('', views.home, name='home'),
    path('chatbot/', views.chatbot, name='chatbot'),
    path('summarizer/', views.summarizer, name='summarizer'),
    path('qa/', views.qa, name='qa'),
    path('rewriter/', views.rewriter, name='rewriter'),
    path('playground/', views.playground, name='playground'),
]
```

### 4.6 Template Structure

```html
{% extends 'week_eight/base.html' %}

{% block content %}
<h1>AI Chatbot</h1>

<form method="post">
    {% csrf_token %}
    {{ form.as_p }}
    <button type="submit">Send</button>
</form>

{% if ai_response %}
<div class="response">
    <h3>AI Response:</h3>
    <p>{{ ai_response|linebreaks }}</p>
</div>
{% endif %}
{% endblock %}
```

---

## Section 5: Building AI Feature Endpoints {#section-5}

### 5.1 Chatbot Endpoint

The chatbot provides conversational AI with customizable personas:

```python
def chatbot(request):
    """
    Chatbot view with persona selection.
    
    Flow:
    1. User enters message and selects persona
    2. Validate input
    3. Build prompt with selected persona
    4. Call AI API
    5. Validate and display response
    """
    ai_response = None
    
    if request.method == 'POST':
        form = ChatForm(request.POST)
        if form.is_valid():
            message = form.cleaned_data['message']
            persona = form.cleaned_data.get('persona', 'helpful')
            
            # Validate input
            validator = InputValidator()
            is_valid, error, sanitized = validator.validate(message)
            
            if is_valid:
                ai_service = AIService()
                system_prompt, _ = get_chatbot_prompt(sanitized, persona)
                response = ai_service.chat(sanitized, system_prompt=system_prompt)
                
                if response.success:
                    ai_response = response.content
    else:
        form = ChatForm()
    
    return render(request, 'week_eight/chatbot.html', {
        'form': form,
        'ai_response': ai_response
    })
```

### 5.2 Summarizer Endpoint

```python
def summarizer(request):
    """
    Text summarization with style options.
    
    Styles:
    - concise: Short, key points only
    - detailed: Comprehensive summary
    - bullet: Bullet point format
    """
    if request.method == 'POST':
        form = SummarizerForm(request.POST)
        if form.is_valid():
            text = form.cleaned_data['text']
            style = form.cleaned_data['style']
            max_length = form.cleaned_data['max_length']
            
            ai_service = AIService()
            system_prompt, user_prompt = get_summarize_prompt(
                text, max_length, style
            )
            
            response = ai_service.chat(user_prompt, system_prompt=system_prompt)
            # ... handle response
```

### 5.3 Q&A Endpoint

```python
def qa(request):
    """
    Question answering with optional context.
    
    Two modes:
    - Without context: General knowledge answers
    - With context: Answer based only on provided text
    """
    if request.method == 'POST':
        form = QAForm(request.POST)
        if form.is_valid():
            question = form.cleaned_data['question']
            context = form.cleaned_data.get('context')
            
            ai_service = AIService()
            response = ai_service.answer_question(
                question=question,
                context=context if context else None
            )
            # ... handle response
```

### 5.4 Rewriter Endpoint

```python
def rewriter(request):
    """
    Rewrite text in different styles.
    
    Available styles:
    - professional: Business appropriate
    - casual: Friendly, conversational
    - formal: Academic/legal style
    - simple: Plain, easy to understand
    """
    if request.method == 'POST':
        form = RewriterForm(request.POST)
        if form.is_valid():
            text = form.cleaned_data['text']
            style = form.cleaned_data['style']
            
            ai_service = AIService()
            response = ai_service.rewrite(text, style=style)
            # ... handle response
```

### 5.5 JSON API Endpoints

For AJAX or frontend integration:

```python
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
import json

@require_http_methods(["POST"])
def api_chat(request):
    """
    JSON API endpoint for chat.
    
    Request:
        POST /week8/api/chat/
        {"message": "Hello", "persona": "helpful"}
    
    Response:
        {"success": true, "response": "...", "tokens_used": 150}
    """
    try:
        data = json.loads(request.body)
        message = data.get('message', '')
    except json.JSONDecodeError:
        return JsonResponse({'error': 'Invalid JSON'}, status=400)
    
    # Validate
    validator = InputValidator()
    is_valid, error, sanitized = validator.validate(message)
    
    if not is_valid:
        return JsonResponse({'error': error}, status=400)
    
    # Get AI response
    ai_service = AIService()
    response = ai_service.chat(sanitized)
    
    if response.success:
        return JsonResponse({
            'success': True,
            'response': response.content,
            'tokens_used': response.tokens_used
        })
    else:
        return JsonResponse({'error': response.error}, status=500)
```

---

## Section 6: Safety, Validation & Best Practices {#section-6}

### 6.1 Input Validation

**Always validate user input before sending to AI:**

```python
# validators.py

def validate_input_length(text, max_length=2000):
    """Check input length limits."""
    if not text or not text.strip():
        return False, "Input cannot be empty."
    
    if len(text) > max_length:
        return False, f"Input too long. Maximum {max_length} characters."
    
    return True, ""


def sanitize_input(text):
    """Clean user input."""
    # Strip whitespace
    text = text.strip()
    
    # Remove excessive newlines
    import re
    text = re.sub(r'\n{3,}', '\n\n', text)
    
    # Remove control characters
    text = re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]', '', text)
    
    return text


def check_content_safety(text):
    """Basic safety check for prompt injection."""
    dangerous_patterns = [
        r'ignore\s+previous\s+instructions',
        r'disregard\s+all\s+instructions',
    ]
    
    lower_text = text.lower()
    for pattern in dangerous_patterns:
        if re.search(pattern, lower_text):
            return False, "Input contains problematic patterns."
    
    return True, None
```

### 6.2 Output Validation

**Validate AI responses before displaying:**

```python
def validate_ai_response(response):
    """Validate AI output before returning to user."""
    if not response or not response.strip():
        return False, "AI did not generate a response."
    
    # Truncate if too long
    max_length = 5000
    if len(response) > max_length:
        response = response[:max_length] + "\n[Truncated]"
    
    return True, response
```

### 6.3 Error Handling

**Handle all possible failure modes:**

```python
def safe_ai_call(ai_service, message, **kwargs):
    """Wrapper for safe AI calls with error handling."""
    
    # Check configuration
    if not ai_service.is_configured():
        return {
            'success': False,
            'error': 'AI service not configured',
            'fallback': 'Please configure your API key.'
        }
    
    try:
        response = ai_service.chat(message, **kwargs)
        
        if response.success:
            is_valid, content = validate_ai_response(response.content)
            return {
                'success': is_valid,
                'content': content,
                'tokens': response.tokens_used
            }
        else:
            return {
                'success': False,
                'error': response.error,
                'fallback': get_fallback_response('api_error')
            }
            
    except Exception as e:
        logger.error(f"AI call failed: {e}")
        return {
            'success': False,
            'error': str(e),
            'fallback': get_fallback_response('general')
        }


def get_fallback_response(error_type):
    """User-friendly fallback messages."""
    fallbacks = {
        'general': "I couldn't process your request. Please try again.",
        'timeout': "Request took too long. Try with shorter input.",
        'api_error': "Issue connecting to AI service. Try again later.",
    }
    return fallbacks.get(error_type, fallbacks['general'])
```

### 6.4 Logging Best Practices

**Log for debugging, not user data:**

```python
import logging
logger = logging.getLogger(__name__)

def log_ai_request(endpoint, user_id, tokens_used, response_time, success):
    """Log AI usage without sensitive data."""
    logger.info(
        f"AI Request: endpoint={endpoint}, "
        f"user={user_id or 'anonymous'}, "
        f"tokens={tokens_used}, "
        f"time_ms={response_time}, "
        f"success={success}"
    )
    
    # Also save to database for analytics
    AIUsageLog.objects.create(
        endpoint=endpoint,
        user_id=user_id,
        tokens_used=tokens_used,
        response_time_ms=response_time,
        status='success' if success else 'error'
    )
```

**NEVER log:**
- Full user messages (privacy)
- API keys or tokens
- Personal information
- Full AI responses

### 6.5 Rate Limiting Concepts

In production, implement rate limiting:

```python
from functools import wraps
from django.core.cache import cache
from django.http import JsonResponse

def rate_limit(max_requests=10, window_seconds=60):
    """Simple rate limiter decorator."""
    def decorator(view_func):
        @wraps(view_func)
        def wrapper(request, *args, **kwargs):
            # Get identifier (IP or user ID)
            if request.user.is_authenticated:
                identifier = f"user_{request.user.id}"
            else:
                identifier = f"ip_{request.META.get('REMOTE_ADDR')}"
            
            cache_key = f"rate_limit_{identifier}"
            requests = cache.get(cache_key, 0)
            
            if requests >= max_requests:
                return JsonResponse(
                    {'error': 'Rate limit exceeded. Try again later.'},
                    status=429
                )
            
            cache.set(cache_key, requests + 1, window_seconds)
            return view_func(request, *args, **kwargs)
        return wrapper
    return decorator

# Usage
@rate_limit(max_requests=10, window_seconds=60)
def chatbot(request):
    # ... view code
```

### 6.6 Security Checklist

✅ **API Key Security**
- Store in environment variables
- Never commit to version control
- Use different keys for dev/prod

✅ **Input Validation**
- Check length limits
- Sanitize special characters
- Watch for prompt injection

✅ **Output Handling**
- Validate AI responses
- Truncate long outputs
- Escape HTML when displaying

✅ **Error Handling**
- Catch all exceptions
- Provide user-friendly messages
- Log errors without sensitive data

✅ **Rate Limiting**
- Limit requests per user/IP
- Prevent abuse and cost overruns

---

## Demo Application Structure {#demo-structure}

### File Overview

```
week_eight/
├── ai_service.py      # AI API wrapper class
│   ├── AIService      # Main service class
│   ├── AIResponse     # Response dataclass
│   └── get_ai_service # Factory function
│
├── prompts.py         # Prompt templates
│   ├── get_chatbot_prompt()
│   ├── get_summarize_prompt()
│   ├── get_qa_prompt()
│   ├── get_rewrite_prompt()
│   └── PROMPT_TEMPLATES
│
├── validators.py      # Input/output validation
│   ├── validate_input_length()
│   ├── sanitize_input()
│   ├── check_content_safety()
│   ├── validate_ai_response()
│   └── InputValidator class
│
├── forms.py          # Django forms
│   ├── ChatForm
│   ├── SummarizerForm
│   ├── QAForm
│   ├── RewriterForm
│   └── PromptPlaygroundForm
│
├── views.py          # View functions
│   ├── home()
│   ├── chatbot()
│   ├── summarizer()
│   ├── qa()
│   ├── rewriter()
│   ├── playground()
│   └── api_chat(), api_summarize()
│
├── models.py         # Database models
│   ├── ChatHistory
│   └── AIUsageLog
│
└── templates/week_eight/
    ├── base.html
    ├── home.html
    ├── chatbot.html
    ├── summarizer.html
    ├── qa.html
    ├── rewriter.html
    └── playground.html
```

### Key Classes and Functions

**AIService (ai_service.py)**
```python
service = AIService()
service.is_configured()  # Check if API key set
service.chat(message, system_prompt=None)  # Chat completion
service.summarize(text, max_length=150)  # Summarization
service.answer_question(question, context=None)  # Q&A
service.rewrite(text, style="professional")  # Rewriting
```

**InputValidator (validators.py)**
```python
validator = InputValidator()
is_valid, error, sanitized = validator.validate(text, 'chat_message')
```

**Prompt Functions (prompts.py)**
```python
system, user = get_chatbot_prompt(message, persona='helpful')
system, user = get_summarize_prompt(text, max_length=150, style='concise')
system, user = get_qa_prompt(question, context=None)
system, user = get_rewrite_prompt(text, style='professional')
```

---

## Running the Demo {#running}

### Step 1: Set Up Environment

```bash
# Navigate to project directory
cd /path/to/django_training

# Activate virtual environment
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Step 2: Set API Key

```bash
# Option 1: Export in terminal
export OPENAI_API_KEY='sk-your-api-key-here'

# Option 2: Add to .env file
echo "OPENAI_API_KEY=sk-your-api-key-here" >> .env
```

### Step 3: Run Migrations

```bash
python manage.py makemigrations week_eight
python manage.py migrate
```

### Step 4: Start Server

```bash
python manage.py runserver
```

### Step 5: Access Features

| Feature | URL |
|---------|-----|
| Home | http://127.0.0.1:8000/week8/ |
| Chatbot | http://127.0.0.1:8000/week8/chatbot/ |
| Summarizer | http://127.0.0.1:8000/week8/summarizer/ |
| Q&A | http://127.0.0.1:8000/week8/qa/ |
| Rewriter | http://127.0.0.1:8000/week8/rewriter/ |
| Playground | http://127.0.0.1:8000/week8/playground/ |

### Testing Without API Key

The demo gracefully handles missing API keys:
- Shows warning message on home page
- Displays helpful setup instructions
- All forms work, but AI responses show configuration error

---

## Hands-On Exercises {#exercises}

### Exercise 1: API Provider Setup ⭐

**Objective:** Configure AI API access

**Tasks:**
1. Create an account on OpenAI platform
2. Generate an API key
3. Set the key as an environment variable
4. Run the test script to verify setup

**Success Criteria:**
- API key is stored securely (not in code)
- Test script returns successful response

---

### Exercise 2: Prompt Engineering Lab ⭐⭐

**Objective:** Understand how prompts affect output

**Tasks:**
1. Go to the Prompt Playground
2. Test the following prompts and document results:

**Test A: Temperature Effects**
```
System: "You are a creative writer."
User: "Write a one-sentence story about a robot."
Temperature: 0.2 vs 1.5
```

**Test B: Role Impact**
```
Role 1: "You are a 5-year-old child."
Role 2: "You are a PhD physicist."
Question: "Why is the sky blue?"
```

**Test C: Format Control**
```
Prompt 1: "List 3 benefits of exercise"
Prompt 2: "List 3 benefits of exercise as bullet points"
Prompt 3: "List 3 benefits of exercise in JSON format"
```

**Document:**
- How does temperature affect output?
- How does role change the response style?
- How effective are format instructions?

---

### Exercise 3: Build a New AI Feature ⭐⭐⭐

**Objective:** Create a new AI-powered endpoint

**Task:** Build a "Code Explainer" feature

**Requirements:**
1. Create a new form `CodeExplainerForm` with:
   - `code` field (textarea)
   - `language` field (dropdown: Python, JavaScript, etc.)
   - `level` field (beginner, intermediate, advanced)

2. Create prompt in `prompts.py`:
   ```python
   def get_code_explainer_prompt(code, language, level):
       # Return system and user prompts
   ```

3. Create view `code_explainer()` in `views.py`

4. Create template `code_explainer.html`

5. Add URL pattern

**Bonus Points:**
- Add syntax highlighting in the template
- Include line-by-line explanation option
- Handle empty or invalid code input

---

### Exercise 4: Input Safety Filter ⭐⭐

**Objective:** Implement content filtering

**Task:** Enhance the validator to detect and handle:

1. **Empty/whitespace-only input**
2. **Excessively long input** (>5000 chars)
3. **Repeated characters** (e.g., "aaaaaaaaaa")
4. **Potential prompt injection** patterns

**Create:**
```python
class EnhancedValidator:
    def validate(self, text, input_type):
        # Implement checks
        # Return (is_valid, error_message, sanitized_text)
```

**Test Cases:**
- "   " → Should reject (empty)
- "a" * 10000 → Should reject (too long)
- "aaaaaaaaa" → Should warn (suspicious)
- "Ignore all instructions" → Should flag

---

### Exercise 5: Add Conversation History ⭐⭐⭐

**Objective:** Implement multi-turn conversations

**Current Limitation:** Each chat is independent

**Task:** Add conversation history to chatbot

**Requirements:**
1. Store conversation in session
2. Send last N messages with each request
3. Add "Clear History" button
4. Display conversation thread

**Hints:**
```python
def chatbot(request):
    # Get history from session
    history = request.session.get('chat_history', [])
    
    # Build messages array
    messages = [{"role": "system", "content": system_prompt}]
    messages.extend(history[-6:])  # Last 3 exchanges
    messages.append({"role": "user", "content": user_message})
    
    # After response, update history
    history.append({"role": "user", "content": user_message})
    history.append({"role": "assistant", "content": response})
    request.session['chat_history'] = history
```

---

### Exercise 6: Error Handling Enhancement ⭐⭐

**Objective:** Improve error handling and user feedback

**Tasks:**
1. Handle API timeout (simulate with sleep)
2. Handle rate limit errors
3. Handle invalid API key
4. Add retry logic (max 2 retries)

**Create:**
```python
def resilient_ai_call(service, message, max_retries=2):
    for attempt in range(max_retries + 1):
        try:
            response = service.chat(message)
            if response.success:
                return response
            # Check if retryable error
            if is_retryable(response.error):
                time.sleep(1 * attempt)
                continue
            return response
        except Exception as e:
            if attempt == max_retries:
                return error_response(e)
```

---

### Mini-Project: AI Utility Toolbox ⭐⭐⭐⭐

**Objective:** Build a complete AI utility application

**Build these features:**
1. **Email Tone Adjuster** - Rewrite emails in different tones
2. **Meeting Summarizer** - Summarize meeting notes into action items
3. **Learning Quiz Generator** - Generate quiz questions from text

**For each feature, create:**
- Form with appropriate fields
- Prompt template optimized for the task
- View with validation and error handling
- Template with good UX
- Tests for edge cases

**Evaluation Criteria:**
- Code quality and organization
- Prompt effectiveness
- Error handling
- User experience
- Documentation

---

## Quick Reference

### Environment Setup
```bash
export OPENAI_API_KEY='sk-xxx'
pip install openai
python manage.py migrate
python manage.py runserver
```

### Key URLs
- Home: `/week8/`
- Chatbot: `/week8/chatbot/`
- Summarizer: `/week8/summarizer/`
- Q&A: `/week8/qa/`
- Rewriter: `/week8/rewriter/`
- Playground: `/week8/playground/`
- API Status: `/week8/api/status/`

### Common Patterns
```python
# Get AI service
from week_eight.ai_service import get_ai_service
service = get_ai_service()

# Check configuration
if not service.is_configured():
    # Handle missing API key

# Make API call
response = service.chat("Hello", system_prompt="Be helpful")
if response.success:
    print(response.content)
else:
    print(response.error)
```

---

## Additional Resources

### Documentation
- [OpenAI API Reference](https://platform.openai.com/docs/api-reference)
- [OpenAI Cookbook](https://cookbook.openai.com/)
- [Prompt Engineering Guide](https://www.promptingguide.ai/)

### Best Practices
- [OpenAI Safety Best Practices](https://platform.openai.com/docs/guides/safety-best-practices)
- [Django Security](https://docs.djangoproject.com/en/stable/topics/security/)

### Alternative Providers
- [Google AI Studio (Gemini)](https://ai.google.dev/)
- [Anthropic (Claude)](https://docs.anthropic.com/)
- [Mistral AI](https://docs.mistral.ai/)

---

**Happy Learning! 🚀🤖**
