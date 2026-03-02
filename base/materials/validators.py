from rest_framework.serializers import ValidationError
from urllib.parse import urlparse


def validate_youtube_link(value):
    """
    Разрешает только ссылки на youtube.com.
    Любые другие внешние ресурсы запрещены.
    """
    if value:
        parsed = urlparse(value)
        domain = parsed.netloc.lower()

        if "youtube.com" not in domain:
            raise ValidationError(
                "Разрешены ссылки только на youtube.com"
            )