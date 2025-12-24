"""
Week 8: Forms for AI Features

This module contains Django forms for handling user input
to AI endpoints with proper validation and sanitization.
"""

from django import forms


class ChatForm(forms.Form):
    """
    Form for chatbot interactions.
    
    Includes validation for message length and content.
    """
    message = forms.CharField(
        label="Your Message",
        max_length=2000,
        min_length=1,
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'rows': 3,
            'placeholder': 'Type your message here...',
            'id': 'chat-message'
        }),
        help_text="Enter your message (max 2000 characters)"
    )
    
    persona = forms.ChoiceField(
        label="AI Persona",
        choices=[
            ('helpful', 'Helpful Assistant'),
            ('friendly', 'Friendly Companion'),
            ('professional', 'Professional Advisor'),
            ('technical', 'Technical Expert'),
        ],
        initial='helpful',
        widget=forms.Select(attrs={
            'class': 'form-select',
            'id': 'chat-persona'
        }),
        required=False
    )
    
    def clean_message(self):
        """
        Validate and sanitize the message.
        
        This is an example of input sanitization before sending to AI.
        """
        message = self.cleaned_data.get('message', '').strip()
        
        # Check for empty message
        if not message:
            raise forms.ValidationError("Message cannot be empty.")
        
        # Check minimum length
        if len(message) < 2:
            raise forms.ValidationError("Message is too short. Please provide more detail.")
        
        return message


class SummarizerForm(forms.Form):
    """
    Form for text summarization.
    """
    text = forms.CharField(
        label="Text to Summarize",
        max_length=10000,
        min_length=50,
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'rows': 8,
            'placeholder': 'Paste the text you want to summarize here...',
            'id': 'summarize-text'
        }),
        help_text="Enter text to summarize (50-10,000 characters)"
    )
    
    style = forms.ChoiceField(
        label="Summary Style",
        choices=[
            ('concise', 'Concise (Short summary)'),
            ('detailed', 'Detailed (Comprehensive summary)'),
            ('bullet', 'Bullet Points'),
        ],
        initial='concise',
        widget=forms.Select(attrs={
            'class': 'form-select',
            'id': 'summarize-style'
        })
    )
    
    max_length = forms.IntegerField(
        label="Max Summary Length (words)",
        min_value=50,
        max_value=500,
        initial=150,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'id': 'summarize-max-length'
        }),
        help_text="Target maximum words for the summary"
    )
    
    def clean_text(self):
        """Validate the text input."""
        text = self.cleaned_data.get('text', '').strip()
        
        if len(text) < 50:
            raise forms.ValidationError(
                "Text is too short to summarize. Please provide at least 50 characters."
            )
        
        return text


class QAForm(forms.Form):
    """
    Form for question-answering feature.
    """
    question = forms.CharField(
        label="Your Question",
        max_length=1000,
        min_length=5,
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'rows': 2,
            'placeholder': 'Ask your question here...',
            'id': 'qa-question'
        }),
        help_text="Enter your question (5-1000 characters)"
    )
    
    context = forms.CharField(
        label="Context (Optional)",
        max_length=5000,
        required=False,
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'rows': 5,
            'placeholder': 'Optionally provide context for the AI to base its answer on...',
            'id': 'qa-context'
        }),
        help_text="Provide context if you want the AI to answer based on specific information"
    )
    
    def clean_question(self):
        """Validate the question."""
        question = self.cleaned_data.get('question', '').strip()
        
        if not question.endswith('?'):
            # Not strictly required, but helps clarify it's a question
            pass
        
        return question


class RewriterForm(forms.Form):
    """
    Form for text rewriting feature.
    """
    text = forms.CharField(
        label="Text to Rewrite",
        max_length=5000,
        min_length=10,
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'rows': 6,
            'placeholder': 'Enter the text you want to rewrite...',
            'id': 'rewrite-text'
        }),
        help_text="Enter text to rewrite (10-5000 characters)"
    )
    
    style = forms.ChoiceField(
        label="Target Style",
        choices=[
            ('professional', 'Professional'),
            ('casual', 'Casual'),
            ('formal', 'Formal'),
            ('simple', 'Simple (Easy to understand)'),
            ('academic', 'Academic'),
        ],
        initial='professional',
        widget=forms.Select(attrs={
            'class': 'form-select',
            'id': 'rewrite-style'
        })
    )
    
    def clean_text(self):
        """Validate the text input."""
        text = self.cleaned_data.get('text', '').strip()
        
        if len(text) < 10:
            raise forms.ValidationError(
                "Text is too short to rewrite. Please provide at least 10 characters."
            )
        
        return text


class PromptPlaygroundForm(forms.Form):
    """
    Form for the prompt playground - allows testing custom prompts.
    """
    system_prompt = forms.CharField(
        label="System Prompt",
        max_length=2000,
        required=False,
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'rows': 4,
            'placeholder': 'Define the AI\'s role and behavior (e.g., "You are a helpful coding assistant...")',
            'id': 'playground-system'
        }),
        help_text="Optional: Define how the AI should behave"
    )
    
    user_prompt = forms.CharField(
        label="User Prompt",
        max_length=5000,
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'rows': 6,
            'placeholder': 'Enter your prompt or question...',
            'id': 'playground-user'
        }),
        help_text="Your message or instruction to the AI"
    )
    
    temperature = forms.FloatField(
        label="Temperature",
        min_value=0.0,
        max_value=2.0,
        initial=0.7,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'step': '0.1',
            'id': 'playground-temperature'
        }),
        help_text="Creativity level (0=focused, 2=creative)"
    )
    
    max_tokens = forms.IntegerField(
        label="Max Tokens",
        min_value=50,
        max_value=2000,
        initial=500,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'id': 'playground-max-tokens'
        }),
        help_text="Maximum response length in tokens"
    )
