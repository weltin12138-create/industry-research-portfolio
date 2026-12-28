"""Public web base URL, shared by the builder, verifier and static export."""
import os
from urllib.parse import urlsplit

DEFAULT_SITE_URL = 'https://weltinresearch.cn/'
LEGACY_SITE_URL = 'https://weltin12138-create.github.io/industry-research-portfolio/'

def site_url():
    value = os.environ.get('WELTIN_SITE_URL', DEFAULT_SITE_URL).rstrip('/') + '/'
    parsed = urlsplit(value)
    if (parsed.scheme != 'https' or not parsed.hostname or parsed.username or parsed.password
            or parsed.query or parsed.fragment or '..' in parsed.path.split('/')):
        raise ValueError('WELTIN_SITE_URL must be an absolute HTTPS site URL.')
    return value
