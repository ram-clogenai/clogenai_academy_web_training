"""
Week 8: Input Validation and Safety Utilities

This module contains functions for validating and sanitizing user input
before sending it to AI APIs. Safety is crucial when handling user input
that will be processed by AI models.

SAFETY BEST PRACTICES:
1. Always validate input length
2. Sanitize potentially harmful content
3. Never log sensitive user data
4. Implement rate limiting in production
5. Validate AI output before displaying
"""

import re
from typing import Tuple, Optional


# Maximum lengths for different input types
MAX_LENGTHS = {
    'chat_message': 2000,
    'summarize_text': 10000,
    'question': 1000,
    'context': 5000,
    'rewrite_text': 5000,
}

# Minimum lengths for inputs
MIN_LENGTHS = {
    'chat_message': 1,
    'summarize_text': 50,
    'question': 5,
    'rewrite_text': 10,
}


def validate_input_length(
    text: str,
    input_type: str = 'chat_message'
) -> Tuple[bool, str]:
    """
    Validate that input text meets length requirements.
    
    Args:
        text: The input text to validate
        input_type: Type of input (chat_message, summarize_text, etc.)
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    if not text or not text.strip():
        return False, "Input cannot be empty."
    
    text = text.strip()
    min_len = MIN_LENGTHS.get(input_type, 1)
    max_len = MAX_LENGTHS.get(input_type, 2000)
    
    if len(text) < min_len:
        return False, f"Input is too short. Minimum length is {min_len} characters."
    
    if len(text) > max_len:
        return False, f"Input is too long. Maximum length is {max_len} characters."
    
    return True, ""


def sanitize_input(text: str) -> str:
    """
    Basic sanitization of user input.
    
    This removes potentially problematic characters while preserving
    the core content.
    
    Args:
        text: Input text to sanitize
        
    Returns:
        Sanitized text
    """
    if not text:
        return ""
    
    # Strip leading/trailing whitespace
    text = text.strip()
    
    # Replace multiple consecutive newlines with double newline
    text = re.sub(r'\n{3,}', '\n\n', text)
    
    # Replace multiple consecutive spaces with single space
    text = re.sub(r' {2,}', ' ', text)
    
    # Remove null bytes and other control characters (except newlines and tabs)
    text = re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]', '', text)
    
    return text


def check_content_safety(text: str) -> Tuple[bool, Optional[str]]:
    """
    Basic content safety check.
    
    This is a simple example - production systems should use more
    sophisticated content moderation (e.g., AI-based moderation APIs).
    
    Args:
        text: Text to check
        
    Returns:
        Tuple of (is_safe, warning_message)
    """
    # Convert to lowercase for checking
    lower_text = text.lower()
    
    # This is a very basic example - real systems need more sophisticated checks
    # You might want to use content moderation APIs in production
    
    # Check for obviously problematic patterns (example only)
    # In production, use a proper content moderation service
    
    # Check for potential prompt injection attempts
    injection_patterns = [
        r'ignore\s+(previous|above|all)\s+instructions',
        r'disregard\s+(previous|above|all)\s+instructions',
        r'forget\s+(everything|all|previous)',
    ]
    
    for pattern in injection_patterns:
        if re.search(pattern, lower_text):
            return False, "Your message contains patterns that may be problematic. Please rephrase."
    
    return True, None


def truncate_output(text: str, max_length: int = 5000) -> str:
    """
    Truncate AI output to a maximum length.
    
    This prevents extremely long responses from causing issues.
    
    Args:
        text: Output text to truncate
        max_length: Maximum allowed length
        
    Returns:
        Truncated text with indicator if truncated
    """
    if not text:
        return ""
    
    if len(text) <= max_length:
        return text
    
    # Truncate and add indicator
    truncated = text[:max_length - 50]  # Leave room for truncation message
    
    # Try to truncate at a sentence boundary
    last_period = truncated.rfind('.')
    last_newline = truncated.rfind('\n')
    
    cut_point = max(last_period, last_newline)
    if cut_point > max_length // 2:  # Only use if reasonably far into text
        truncated = truncated[:cut_point + 1]
    
    return truncated + "\n\n[Response truncated due to length]"


def validate_ai_response(response: str) -> Tuple[bool, str]:
    """
    Validate AI response before returning to user.
    
    Args:
        response: The AI's response text
        
    Returns:
        Tuple of (is_valid, processed_response)
    """
    if not response or not response.strip():
        return False, "The AI did not generate a response. Please try again."
    
    response = response.strip()
    
    # Truncate if too long
    response = truncate_output(response)
    
    return True, response


def get_fallback_response(error_type: str = 'general') -> str:
    """
    Get a user-friendly fallback response for different error types.
    
    Args:
        error_type: Type of error that occurred
        
    Returns:
        User-friendly error message
    """
    fallbacks = {
        'general': "I'm sorry, I couldn't process your request. Please try again.",
        'timeout': "The request took too long to process. Please try with a shorter input.",
        'rate_limit': "Too many requests. Please wait a moment and try again.",
        'invalid_input': "Your input couldn't be processed. Please check and try again.",
        'api_error': "There was an issue connecting to the AI service. Please try again later.",
        'empty_response': "The AI didn't generate a response. Please try rephrasing your request.",
    }
    
    return fallbacks.get(error_type, fallbacks['general'])


class InputValidator:
    """
    Class for comprehensive input validation.
    
    Usage:
        validator = InputValidator()
        is_valid, error = validator.validate(text, 'chat_message')
    """
    
    def __init__(self, strict_mode: bool = False):
        """
        Initialize validator.
        
        Args:
            strict_mode: If True, applies stricter validation rules
        """
        self.strict_mode = strict_mode
    
    def validate(
        self, 
        text: str, 
        input_type: str = 'chat_message'
    ) -> Tuple[bool, Optional[str], str]:
        """
        Perform full validation on input.
        
        Args:
            text: Input text to validate
            input_type: Type of input
            
        Returns:
            Tuple of (is_valid, error_message, sanitized_text)
        """
        # Step 1: Basic sanitization
        sanitized = sanitize_input(text)
        
        # Step 2: Length validation
        is_valid, error = validate_input_length(sanitized, input_type)
        if not is_valid:
            return False, error, ""
        
        # Step 3: Content safety check
        is_safe, warning = check_content_safety(sanitized)
        if not is_safe:
            return False, warning, ""
        
        return True, None, sanitized
