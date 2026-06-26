# yourapp/templatetags/base64_filters.py
import base64
from django import template

register = template.Library()

@register.filter(name='b64encode')
def b64encode(value):
    """
    Binary data -> base64 string
    Usage in template: data:image/jpeg;base64,{{ photos.main_photo|b64encode }}
    """
    if not value:
        return ''
    if isinstance(value, memoryview):  # Postgres BinaryField case
        value = value.tobytes()
    return base64.b64encode(value).decode('utf-8')
