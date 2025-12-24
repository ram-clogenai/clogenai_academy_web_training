"""
Week 8: AI Service Module

This module handles all communication with AI providers (OpenAI, Gemini, Anthropic).
It provides a clean interface for making API calls with proper error handling,
logging, and response processing.

IMPORTANT SECURITY NOTES:
- Never hardcode API keys in source code
- Always use environment variables for sensitive data
- Never log user's sensitive information
"""

import os
import time
import json
import logging
from typing import Optional, Dict, Any
from dataclasses import dataclass

# Configure logging
logger = logging.getLogger(__name__)


@dataclass
class AIResponse:
    """
    Structured response from AI API calls.
    
    Attributes:
        success: Whether the API call was successful
        content: The AI-generated content (if successful)
        error: Error message (if failed)
        tokens_used: Approximate tokens used
        response_time_ms: Response time in milliseconds
    """
    success: bool
    content: str
    error: str = ""
    tokens_used: int = 0
    response_time_ms: int = 0


class AIServiceError(Exception):
    """Custom exception for AI service errors."""
    pass


class AIService:
    """
    Service class for interacting with AI APIs.
    
    This class provides methods for:
    - Chat completions (conversational AI)
    - Text summarization
    - Question answering
    - Content rewriting
    
    Usage:
        service = AIService()
        response = service.chat("Hello, how are you?")
        if response.success:
            print(response.content)
    """
    
    # Supported AI providers
    PROVIDERS = ['openai', 'gemini', 'anthropic']
    
    # Default configuration
    DEFAULT_MODEL = 'gpt-3.5-turbo'
    DEFAULT_MAX_TOKENS = 1000
    DEFAULT_TEMPERATURE = 0.7
    DEFAULT_TIMEOUT = 30  # seconds
    
    def __init__(self, provider: str = 'openai'):
        """
        Initialize the AI service.
        
        Args:
            provider: AI provider to use ('openai', 'gemini', 'anthropic')
        """
        self.provider = provider.lower()
        self.api_key = self._get_api_key()
        self._validate_setup()
    
    def _get_api_key(self) -> Optional[str]:
        """
        Retrieve API key from environment variables.
        
        Returns:
            API key string or None if not found
        """
        key_mapping = {
            'openai': 'OPENAI_API_KEY',
            'gemini': 'GEMINI_API_KEY',
            'anthropic': 'ANTHROPIC_API_KEY',
        }
        
        env_var = key_mapping.get(self.provider, 'OPENAI_API_KEY')
        return os.environ.get(env_var)
    
    def _validate_setup(self) -> None:
        """Validate that the service is properly configured."""
        if self.provider not in self.PROVIDERS:
            raise AIServiceError(
                f"Unsupported provider: {self.provider}. "
                f"Supported: {', '.join(self.PROVIDERS)}"
            )
    
    def is_configured(self) -> bool:
        """
        Check if the AI service is properly configured with an API key.
        
        Returns:
            True if API key is available, False otherwise
        """
        return bool(self.api_key)
    
    def chat(
        self,
        message: str,
        system_prompt: Optional[str] = None,
        model: Optional[str] = None,
        temperature: float = DEFAULT_TEMPERATURE,
        max_tokens: int = DEFAULT_MAX_TOKENS,
    ) -> AIResponse:
        """
        Send a chat message to the AI and get a response.
        
        Args:
            message: User's message to send
            system_prompt: Optional system prompt to set AI behavior
            model: Model to use (defaults to gpt-3.5-turbo)
            temperature: Creativity level (0-2, default 0.7)
            max_tokens: Maximum response length
            
        Returns:
            AIResponse object with the result
        """
        if not self.is_configured():
            return AIResponse(
                success=False,
                content="",
                error="AI service not configured. Please set the API key in environment variables."
            )
        
        start_time = time.time()
        
        try:
            if self.provider == 'openai':
                return self._call_openai(
                    message=message,
                    system_prompt=system_prompt,
                    model=model or self.DEFAULT_MODEL,
                    temperature=temperature,
                    max_tokens=max_tokens,
                    start_time=start_time
                )
            elif self.provider == 'gemini':
                return self._call_gemini(
                    message=message,
                    system_prompt=system_prompt,
                    start_time=start_time
                )
            elif self.provider == 'anthropic':
                return self._call_anthropic(
                    message=message,
                    system_prompt=system_prompt,
                    start_time=start_time
                )
            else:
                return AIResponse(
                    success=False,
                    content="",
                    error=f"Provider {self.provider} not implemented"
                )
                
        except Exception as e:
            logger.error(f"AI API error: {str(e)}")
            response_time = int((time.time() - start_time) * 1000)
            return AIResponse(
                success=False,
                content="",
                error=f"API call failed: {str(e)}",
                response_time_ms=response_time
            )
    
    def _call_openai(
        self,
        message: str,
        system_prompt: Optional[str],
        model: str,
        temperature: float,
        max_tokens: int,
        start_time: float
    ) -> AIResponse:
        """
        Make API call to OpenAI.
        
        Uses the openai Python package for cleaner implementation.
        """
        try:
            # Import openai package
            from openai import OpenAI
            
            client = OpenAI(api_key=self.api_key)
            
            # Build messages array
            messages = []
            if system_prompt:
                messages.append({"role": "system", "content": system_prompt})
            messages.append({"role": "user", "content": message})
            
            # Make API call
            response = client.chat.completions.create(
                model=model,
                messages=messages,
                temperature=temperature,
                max_tokens=max_tokens,
            )
            
            response_time = int((time.time() - start_time) * 1000)
            
            # Extract response content
            content = response.choices[0].message.content
            tokens_used = response.usage.total_tokens if response.usage else 0
            
            return AIResponse(
                success=True,
                content=content,
                tokens_used=tokens_used,
                response_time_ms=response_time
            )
            
        except ImportError:
            return AIResponse(
                success=False,
                content="",
                error="openai package not installed. Run: pip install openai"
            )
        except Exception as e:
            response_time = int((time.time() - start_time) * 1000)
            return AIResponse(
                success=False,
                content="",
                error=str(e),
                response_time_ms=response_time
            )
    
    def _call_gemini(
        self,
        message: str,
        system_prompt: Optional[str],
        start_time: float
    ) -> AIResponse:
        """
        Make API call to Google Gemini.
        """
        try:
            import google.generativeai as genai
            
            genai.configure(api_key=self.api_key)
            model = genai.GenerativeModel('gemini-1.5-flash')
            
            # Combine system prompt with message if provided
            full_prompt = message
            if system_prompt:
                full_prompt = f"{system_prompt}\n\nUser: {message}"
            
            response = model.generate_content(full_prompt)
            response_time = int((time.time() - start_time) * 1000)
            
            return AIResponse(
                success=True,
                content=response.text,
                response_time_ms=response_time
            )
            
        except ImportError:
            return AIResponse(
                success=False,
                content="",
                error="google-generativeai package not installed. Run: pip install google-generativeai"
            )
        except Exception as e:
            response_time = int((time.time() - start_time) * 1000)
            return AIResponse(
                success=False,
                content="",
                error=str(e),
                response_time_ms=response_time
            )
    
    def _call_anthropic(
        self,
        message: str,
        system_prompt: Optional[str],
        start_time: float
    ) -> AIResponse:
        """
        Make API call to Anthropic Claude.
        """
        try:
            import anthropic
            
            client = anthropic.Anthropic(api_key=self.api_key)
            
            response = client.messages.create(
                model="claude-3-haiku-20240307",
                max_tokens=1024,
                system=system_prompt or "You are a helpful assistant.",
                messages=[
                    {"role": "user", "content": message}
                ]
            )
            
            response_time = int((time.time() - start_time) * 1000)
            content = response.content[0].text
            
            return AIResponse(
                success=True,
                content=content,
                tokens_used=response.usage.input_tokens + response.usage.output_tokens,
                response_time_ms=response_time
            )
            
        except ImportError:
            return AIResponse(
                success=False,
                content="",
                error="anthropic package not installed. Run: pip install anthropic"
            )
        except Exception as e:
            response_time = int((time.time() - start_time) * 1000)
            return AIResponse(
                success=False,
                content="",
                error=str(e),
                response_time_ms=response_time
            )
    
    def summarize(self, text: str, max_length: int = 150) -> AIResponse:
        """
        Summarize the given text.
        
        Args:
            text: Text to summarize
            max_length: Approximate maximum length of summary in words
            
        Returns:
            AIResponse with the summary
        """
        from .prompts import get_summarize_prompt
        
        system_prompt, user_prompt = get_summarize_prompt(text, max_length)
        return self.chat(user_prompt, system_prompt=system_prompt)
    
    def answer_question(self, question: str, context: Optional[str] = None) -> AIResponse:
        """
        Answer a question, optionally with provided context.
        
        Args:
            question: The question to answer
            context: Optional context to base the answer on
            
        Returns:
            AIResponse with the answer
        """
        from .prompts import get_qa_prompt
        
        system_prompt, user_prompt = get_qa_prompt(question, context)
        return self.chat(user_prompt, system_prompt=system_prompt)
    
    def rewrite(self, text: str, style: str = "professional") -> AIResponse:
        """
        Rewrite text in a different style.
        
        Args:
            text: Text to rewrite
            style: Target style (professional, casual, formal, simple)
            
        Returns:
            AIResponse with the rewritten text
        """
        from .prompts import get_rewrite_prompt
        
        system_prompt, user_prompt = get_rewrite_prompt(text, style)
        return self.chat(user_prompt, system_prompt=system_prompt)


# Convenience function for quick usage
def get_ai_service(provider: str = 'openai') -> AIService:
    """
    Factory function to get an AI service instance.
    
    Args:
        provider: AI provider to use
        
    Returns:
        Configured AIService instance
    """
    return AIService(provider=provider)
