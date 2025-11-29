from django import forms
from django.core.exceptions import ValidationError
from .models import ContactMessage, Feedback, NewsletterSubscription


class ContactForm(forms.ModelForm):
    """
    Contact form with custom validation and honeypot field.
    Demonstrates field-level validation, custom widgets, and security best practices.
    """
    # Honeypot field - should remain empty (hidden via CSS)
    honeypot = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={'style': 'display:none', 'tabindex': '-1', 'autocomplete': 'off'})
    )
    
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'subject', 'message', 'attachment']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your full name',
                'required': True
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'your.email@example.com',
                'required': True
            }),
            'subject': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Brief subject line'
            }),
            'message': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5,
                'placeholder': 'Tell us what\'s on your mind...',
                'required': True
            }),
            'attachment': forms.FileInput(attrs={
                'class': 'form-control',
                'accept': '.pdf,.doc,.docx,.txt,.png,.jpg,.jpeg'
            })
        }
        labels = {
            'name': 'Full Name',
            'email': 'Email Address',
            'subject': 'Subject (Optional)',
            'message': 'Your Message',
            'attachment': 'Attachment (Optional)'
        }

    def clean_honeypot(self):
        """Reject form if honeypot field is filled (likely a bot)"""
        honeypot = self.cleaned_data.get('honeypot')
        if honeypot:
            raise ValidationError('Bot submission detected.')
        return honeypot

    def clean_email(self):
        """Validate email format and block certain domains"""
        email = self.cleaned_data.get('email')
        if email:
            # Basic validation
            if '@' not in email or '.' not in email.split('@')[-1]:
                raise ValidationError('Enter a valid email address.')
            
            # Block disposable email domains (example)
            blocked_domains = ['tempmail.com', 'throwaway.email', '10minutemail.com']
            domain = email.split('@')[-1].lower()
            if domain in blocked_domains:
                raise ValidationError('Please use a permanent email address.')
        return email

    def clean_message(self):
        """Validate message length and content"""
        message = self.cleaned_data.get('message')
        if message:
            if len(message) < 10:
                raise ValidationError('Message must be at least 10 characters long.')
            if len(message) > 5000:
                raise ValidationError('Message cannot exceed 5000 characters.')
        return message

    def clean(self):
        """Cross-field validation"""
        cleaned_data = super().clean()
        subject = cleaned_data.get('subject')
        message = cleaned_data.get('message')
        
        # If subject is empty, use first 50 chars of message
        if not subject and message:
            cleaned_data['subject'] = message[:50]
        
        return cleaned_data


class FeedbackForm(forms.ModelForm):
    """
    Feedback submission form with rating choices and custom validation.
    Demonstrates choices, widgets, and validation patterns.
    """
    
    class Meta:
        model = Feedback
        fields = ['name', 'email', 'rating', 'comments', 'attachment']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your name (optional)'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'your.email@example.com (optional)'
            }),
            'rating': forms.RadioSelect(attrs={
                'class': 'rating-radio'
            }),
            'comments': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Share your thoughts with us...'
            }),
            'attachment': forms.FileInput(attrs={
                'class': 'form-control',
                'accept': 'image/*'
            })
        }
        labels = {
            'name': 'Name (Optional)',
            'email': 'Email (Optional)',
            'rating': 'How would you rate your experience?',
            'comments': 'Additional Comments',
            'attachment': 'Screenshot (Optional)'
        }

    def clean_rating(self):
        """Validate rating is within acceptable range"""
        rating = self.cleaned_data.get('rating')
        if rating is None:
            return 5  # Default rating
        if rating < 1 or rating > 5:
            raise ValidationError('Rating must be between 1 and 5.')
        return rating

    def clean(self):
        """Require either name or email for non-anonymous feedback"""
        cleaned_data = super().clean()
        name = cleaned_data.get('name')
        email = cleaned_data.get('email')
        comments = cleaned_data.get('comments')
        
        # If comments provided, require at least name or email
        if comments and not name and not email:
            raise ValidationError(
                'Please provide at least your name or email if submitting comments.'
            )
        
        return cleaned_data


class NewsletterForm(forms.ModelForm):
    """
    Simple newsletter subscription form.
    Demonstrates basic form with minimal fields and simple validation.
    """
    agree_terms = forms.BooleanField(
        required=True,
        label='I agree to receive newsletter emails',
        widget=forms.CheckboxInput(attrs={'class': 'form-check-input'})
    )
    
    class Meta:
        model = NewsletterSubscription
        fields = ['name', 'email']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your name'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'your.email@example.com',
                'required': True
            })
        }

    def clean_email(self):
        """Check if email is already subscribed"""
        email = self.cleaned_data.get('email')
        if NewsletterSubscription.objects.filter(email=email, is_active=True).exists():
            raise ValidationError('This email is already subscribed to our newsletter.')
        return email


class StyledContactForm(forms.Form):
    """
    Non-model form demonstrating custom HTML rendering and styling.
    Used for frontend basics demonstration.
    """
    name = forms.CharField(
        max_length=100,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'styled-input',
            'placeholder': 'John Doe'
        }),
        label='Your Name'
    )
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            'class': 'styled-input',
            'placeholder': 'john@example.com'
        }),
        label='Email Address'
    )
    phone = forms.CharField(
        max_length=20,
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'styled-input',
            'placeholder': '(555) 123-4567',
            'pattern': r'[\d\s\(\)\-\+]+'
        }),
        label='Phone Number (Optional)'
    )
    message = forms.CharField(
        required=True,
        widget=forms.Textarea(attrs={
            'class': 'styled-textarea',
            'rows': 5,
            'placeholder': 'Type your message here...'
        }),
        label='Your Message'
    )
    contact_method = forms.ChoiceField(
        choices=[
            ('email', 'Email'),
            ('phone', 'Phone'),
            ('either', 'Either')
        ],
        required=True,
        widget=forms.RadioSelect(attrs={'class': 'contact-method-radio'}),
        label='Preferred Contact Method',
        initial='email'
    )

    def clean(self):
        """Cross-field validation for contact method"""
        cleaned_data = super().clean()
        contact_method = cleaned_data.get('contact_method')
        phone = cleaned_data.get('phone')
        
        if contact_method == 'phone' and not phone:
            raise ValidationError('Phone number is required when phone is selected as contact method.')
        
        return cleaned_data
