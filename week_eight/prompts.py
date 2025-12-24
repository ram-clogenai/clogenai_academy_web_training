"""
Week 8: Prompt Templates Module

This module contains reusable prompt templates for different AI tasks.
Good prompt engineering is crucial for getting high-quality responses from AI models.

PROMPT STRUCTURE BEST PRACTICES:
1. Role: Define who the AI should act as
2. Instructions: Clear, specific directions
3. Context: Relevant background information
4. Format: Expected output structure
5. Constraints: Limitations or rules to follow

Each function returns a tuple of (system_prompt, user_prompt).
"""

from typing import Tuple, Optional


# =============================================================================
# CHATBOT PROMPTS
# =============================================================================

def get_chatbot_prompt(user_message: str, persona: str = "helpful") -> Tuple[str, str]:
    """
    Get prompts for general chatbot conversation.
    
    Args:
        user_message: The user's message
        persona: The chatbot persona (helpful, friendly, professional, technical)
        
    Returns:
        Tuple of (system_prompt, user_prompt)
    """
    personas = {
        "helpful": """You are a helpful AI assistant. Your role is to:
- Provide clear, accurate, and useful responses
- Be concise but thorough
- Ask clarifying questions if needed
- Admit when you don't know something
- Be friendly and professional""",
        
        "friendly": """You are a friendly and approachable AI assistant. Your role is to:
- Be warm and conversational in your responses
- Use casual language while staying helpful
- Add appropriate emoji occasionally 😊
- Make the user feel comfortable asking questions
- Keep responses engaging and easy to read""",
        
        "professional": """You are a professional AI assistant for business communications. Your role is to:
- Maintain a formal, business-appropriate tone
- Provide structured and organized responses
- Focus on clarity and precision
- Offer actionable insights when relevant
- Be respectful and courteous""",
        
        "technical": """You are a technical AI assistant specializing in software and programming. Your role is to:
- Provide accurate technical information
- Include code examples when relevant
- Explain concepts clearly for developers
- Reference best practices and documentation
- Be precise with technical terminology"""
    }
    
    system_prompt = personas.get(persona, personas["helpful"])
    user_prompt = user_message
    
    return system_prompt, user_prompt


# =============================================================================
# SUMMARIZATION PROMPTS
# =============================================================================

def get_summarize_prompt(
    text: str, 
    max_length: int = 150,
    style: str = "concise"
) -> Tuple[str, str]:
    """
    Get prompts for text summarization.
    
    Args:
        text: The text to summarize
        max_length: Target summary length in words
        style: Summarization style (concise, detailed, bullet)
        
    Returns:
        Tuple of (system_prompt, user_prompt)
    """
    styles = {
        "concise": f"""You are a professional summarizer. Your task is to:
- Create clear, concise summaries
- Capture the main points and key information
- Keep the summary under {max_length} words
- Maintain the original meaning and tone
- Use clear, simple language""",
        
        "detailed": f"""You are an expert summarizer. Your task is to:
- Create comprehensive summaries that preserve important details
- Include key statistics, names, and specific information
- Organize information logically
- Keep the summary under {max_length} words
- Highlight the most significant points""",
        
        "bullet": f"""You are a summarization specialist. Your task is to:
- Create bullet-point summaries for easy scanning
- Extract 3-7 key points from the text
- Keep each bullet concise (1-2 sentences)
- Order points by importance
- Use clear, action-oriented language"""
    }
    
    system_prompt = styles.get(style, styles["concise"])
    
    user_prompt = f"""Please summarize the following text:

---
{text}
---

Provide a clear summary that captures the essential information."""
    
    return system_prompt, user_prompt


# =============================================================================
# QUESTION & ANSWER PROMPTS
# =============================================================================

def get_qa_prompt(
    question: str, 
    context: Optional[str] = None
) -> Tuple[str, str]:
    """
    Get prompts for question answering.
    
    Args:
        question: The question to answer
        context: Optional context to base the answer on
        
    Returns:
        Tuple of (system_prompt, user_prompt)
    """
    if context:
        system_prompt = """You are a knowledgeable assistant that answers questions based on provided context.

Your guidelines:
- Answer ONLY based on the provided context
- If the context doesn't contain the answer, say "I cannot find this information in the provided context"
- Be precise and cite relevant parts of the context
- Keep answers clear and well-structured
- Don't make up information not in the context"""
        
        user_prompt = f"""Context:
---
{context}
---

Question: {question}

Please answer the question based only on the context provided above."""
    else:
        system_prompt = """You are a knowledgeable assistant that provides accurate, helpful answers.

Your guidelines:
- Provide factual, well-researched answers
- Acknowledge uncertainty when appropriate
- Structure complex answers clearly
- Include relevant examples when helpful
- Cite sources or suggest where to verify information"""
        
        user_prompt = f"Question: {question}\n\nPlease provide a clear and accurate answer."
    
    return system_prompt, user_prompt


# =============================================================================
# REWRITING PROMPTS
# =============================================================================

def get_rewrite_prompt(
    text: str, 
    style: str = "professional"
) -> Tuple[str, str]:
    """
    Get prompts for text rewriting.
    
    Args:
        text: The text to rewrite
        style: Target style (professional, casual, formal, simple, academic)
        
    Returns:
        Tuple of (system_prompt, user_prompt)
    """
    styles = {
        "professional": """You are an expert editor. Rewrite the text in a professional business style:
- Use clear, professional language
- Maintain a confident but not aggressive tone
- Eliminate jargon unless necessary
- Keep sentences concise and impactful
- Ensure proper grammar and structure""",
        
        "casual": """You are a friendly editor. Rewrite the text in a casual, conversational style:
- Use everyday language
- Write as if talking to a friend
- Keep it light and engaging
- Use contractions naturally
- Add personality while staying clear""",
        
        "formal": """You are a formal document editor. Rewrite the text in a formal academic/legal style:
- Use formal vocabulary and structure
- Avoid contractions and colloquialisms
- Maintain an objective, authoritative tone
- Use proper grammatical structures
- Be precise and unambiguous""",
        
        "simple": """You are a clarity expert. Rewrite the text in simple, easy-to-understand language:
- Use short sentences and common words
- Explain complex concepts simply
- Target a general audience (middle school reading level)
- Break down complicated ideas
- Remove unnecessary complexity""",
        
        "academic": """You are an academic editor. Rewrite the text in scholarly style:
- Use academic vocabulary appropriately
- Maintain an objective, analytical tone
- Structure arguments logically
- Be precise with terminology
- Follow academic writing conventions"""
    }
    
    system_prompt = styles.get(style, styles["professional"])
    
    user_prompt = f"""Please rewrite the following text in a {style} style:

---
{text}
---

Provide the rewritten version while preserving the core meaning."""
    
    return system_prompt, user_prompt


# =============================================================================
# CUSTOM PROMPT BUILDER
# =============================================================================

def build_custom_prompt(
    task: str,
    content: str,
    additional_instructions: Optional[str] = None,
    output_format: Optional[str] = None
) -> Tuple[str, str]:
    """
    Build a custom prompt with flexible parameters.
    
    Args:
        task: Description of what the AI should do
        content: The content to process
        additional_instructions: Extra instructions or constraints
        output_format: Desired output format (text, bullet, json, etc.)
        
    Returns:
        Tuple of (system_prompt, user_prompt)
    """
    system_parts = [
        f"You are an AI assistant. Your task is to: {task}",
        "",
        "Guidelines:",
        "- Follow the instructions precisely",
        "- Provide high-quality, accurate output",
        "- Be clear and well-organized"
    ]
    
    if additional_instructions:
        system_parts.append(f"- {additional_instructions}")
    
    if output_format:
        format_instructions = {
            "text": "Provide your response as flowing text.",
            "bullet": "Format your response as bullet points.",
            "json": "Format your response as valid JSON.",
            "numbered": "Format your response as a numbered list.",
            "table": "Format your response as a markdown table if appropriate."
        }
        system_parts.append(f"- Output format: {format_instructions.get(output_format, output_format)}")
    
    system_prompt = "\n".join(system_parts)
    
    user_prompt = f"""Here is the content to process:

---
{content}
---

Please complete the task as instructed."""
    
    return system_prompt, user_prompt


# =============================================================================
# PROMPT TEMPLATES DICTIONARY
# =============================================================================

# Pre-defined prompt templates for quick access
PROMPT_TEMPLATES = {
    "summarize_article": {
        "system": "You are an expert at summarizing news articles and blog posts. Create concise summaries that capture the key points.",
        "user_template": "Summarize this article in 2-3 sentences:\n\n{content}"
    },
    "explain_code": {
        "system": "You are a programming instructor. Explain code clearly for beginners, breaking down complex concepts.",
        "user_template": "Explain what this code does:\n\n```\n{content}\n```"
    },
    "fix_grammar": {
        "system": "You are a grammar expert. Fix grammar and spelling errors while preserving the original meaning and style.",
        "user_template": "Fix any grammar or spelling errors in this text:\n\n{content}"
    },
    "translate_simple": {
        "system": "You are a translator. Translate text accurately while maintaining natural flow.",
        "user_template": "Translate this to {target_language}:\n\n{content}"
    },
    "generate_ideas": {
        "system": "You are a creative brainstorming assistant. Generate diverse, innovative ideas.",
        "user_template": "Generate 5 creative ideas for: {content}"
    }
}


def get_template(template_name: str, **kwargs) -> Tuple[str, str]:
    """
    Get a pre-defined prompt template.
    
    Args:
        template_name: Name of the template to use
        **kwargs: Variables to fill in the template
        
    Returns:
        Tuple of (system_prompt, user_prompt)
    """
    if template_name not in PROMPT_TEMPLATES:
        raise ValueError(f"Unknown template: {template_name}. Available: {list(PROMPT_TEMPLATES.keys())}")
    
    template = PROMPT_TEMPLATES[template_name]
    system_prompt = template["system"]
    user_prompt = template["user_template"].format(**kwargs)
    
    return system_prompt, user_prompt
