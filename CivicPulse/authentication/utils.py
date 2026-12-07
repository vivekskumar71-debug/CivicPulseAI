from django.core.mail import EmailMultiAlternatives

from django.template.loader import render_to_string

from django.conf import settings

def send_email(recipient, subject, context, template) :

    email = EmailMultiAlternatives(
        subject=subject,
        from_email=settings.EMAIL_HOST_USER,
        to=[recipient]
    )

    content = render_to_string(template, context)

    email.attach_alternative(content, mimetype='text/html')

    return email.send()