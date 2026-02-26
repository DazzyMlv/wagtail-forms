<<<<<<< HEAD
=======
# from wagtail.blocks.stream_block import StreamValue

# def render_template_body_with_content(template_body, content_value):
#     """
#     Replace the `content` block inside a StreamValue with actual content_value.
#     """
#     new_stream_data = []

#     for block in template_body:
#         if block.block_type == 'content':
#             # Inject WebPage.body blocks here
#             if isinstance(content_value, StreamValue):
#                 new_stream_data.extend(content_value)
#         else:
#             new_stream_data.append(block)

#     # Rebuild the StreamValue object
#     return StreamValue(template_body.stream_block, new_stream_data, is_lazy=True)


>>>>>>> 71f4d8b163fdc7ab61b1e914cab402831e3a8acc
from django.http import HttpRequest
import httpx
from django.core.cache import cache
from django.utils.text import slugify


def get_client_ip(request: HttpRequest):
<<<<<<< HEAD
    x_forwarded_for = request.META.get("HTTP_X_FORWARDED_FOR")
    if x_forwarded_for:
        return x_forwarded_for.split(",")[0].strip()
    return request.META.get("REMOTE_ADDR")


IPAPI_URL = "https://ipapi.co/{ip}/json/"
=======
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        return x_forwarded_for.split(',')[0].strip()
    return request.META.get('REMOTE_ADDR')


IPAPI_URL = 'https://ipapi.co/{ip}/json/'
>>>>>>> 71f4d8b163fdc7ab61b1e914cab402831e3a8acc
CACHE_TIMEOUT = 60 * 60 * 24 * 7  # 1 week


def get_location_from_ip(ip: str) -> dict:
    if not ip:
<<<<<<< HEAD
        return {"country": "", "city": ""}

    # Use a slugified key to avoid unsafe characters
    cache_key = f"ip-location:{slugify(ip)}"

    if cached := cache.get(cache_key):
        print(f"Cache hit for {cache_key}")
=======
        return {'country': '', 'city': ''}

    # Use a slugified key to avoid unsafe characters
    cache_key = f'ip-location:{slugify(ip)}'

    if cached := cache.get(cache_key):
        print(f'Cache hit for {cache_key}')
>>>>>>> 71f4d8b163fdc7ab61b1e914cab402831e3a8acc
        return cached

    try:
        with httpx.Client(timeout=3.0) as client:
            response = client.get(IPAPI_URL.format(ip=ip))
            if response.status_code == 200:
                data = response.json()
                location = {
<<<<<<< HEAD
                    "country": data.get("country_name", ""),
                    "city": data.get("city", ""),
=======
                    'country': data.get('country_name', ''),
                    'city': data.get('city', ''),
>>>>>>> 71f4d8b163fdc7ab61b1e914cab402831e3a8acc
                }
                cache.set(cache_key, location, CACHE_TIMEOUT)
                return location
    except httpx.RequestError:
        pass

<<<<<<< HEAD
    return {"country": "", "city": ""}
=======
    return {'country': '', 'city': ''}
>>>>>>> 71f4d8b163fdc7ab61b1e914cab402831e3a8acc
