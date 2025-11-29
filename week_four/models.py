from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator, FileExtensionValidator
from django.core.exceptions import ValidationError


def validate_file_size(value):
    """Validate that uploaded file size is less than 2MB"""
    filesize = value.size
    if filesize > 2 * 1024 * 1024:  # 2MB
        raise ValidationError("File size cannot exceed 2MB")
    return value


class ContactMessage(models.Model):
    name = models.CharField(max_length=120, help_text="Your full name")
    email = models.EmailField(help_text="We'll use this to respond to your message")
    subject = models.CharField(max_length=200, blank=True, help_text="Brief subject line")
    message = models.TextField(help_text="Tell us what's on your mind")
    attachment = models.FileField(
        upload_to='contact_attachments/', 
        null=True, 
        blank=True,
        validators=[
            FileExtensionValidator(allowed_extensions=['pdf', 'doc', 'docx', 'txt', 'png', 'jpg']),
            validate_file_size
        ],
        help_text="Optional attachment (PDF, DOC, TXT, PNG, JPG - max 2MB)"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Contact Message'
        verbose_name_plural = 'Contact Messages'

    def __str__(self):
        return f"{self.name} <{self.email}> - {self.subject or 'message'}"


class Feedback(models.Model):
    RATING_CHOICES = [
        (1, '⭐ - Poor'),
        (2, '⭐⭐ - Fair'),
        (3, '⭐⭐⭐ - Good'),
        (4, '⭐⭐⭐⭐ - Very Good'),
        (5, '⭐⭐⭐⭐⭐ - Excellent'),
    ]
    
    name = models.CharField(max_length=100, blank=True, help_text="Your name (optional)")
    email = models.EmailField(blank=True, help_text="Your email (optional)")
    rating = models.PositiveSmallIntegerField(
        default=5, 
        choices=RATING_CHOICES,
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        help_text="Rate your experience from 1 to 5 stars"
    )
    comments = models.TextField(blank=True, help_text="Share your thoughts with us")
    attachment = models.ImageField(
        upload_to='feedback_images/', 
        null=True, 
        blank=True,
        validators=[validate_file_size],
        help_text="Optional screenshot or image (max 2MB)"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Feedback'
        verbose_name_plural = 'Feedbacks'

    def __str__(self):
        return f"Feedback #{self.pk} ({self.rating}/5) by {self.name or 'Anonymous'}"


class NewsletterSubscription(models.Model):
    """Model for newsletter subscription demo"""
    email = models.EmailField(unique=True)
    name = models.CharField(max_length=100, blank=True)
    subscribed_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['-subscribed_at']
        verbose_name = 'Newsletter Subscription'
        verbose_name_plural = 'Newsletter Subscriptions'

    def __str__(self):
        return f"{self.email} ({'active' if self.is_active else 'inactive'})"
