from django.conf import settings
from django.core.cache import cache
from django.http import JsonResponse


class RateLimiterMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
        self.limit = getattr(settings, "RATE_LIMIT_REQUESTS", 60)
        self.window = getattr(settings, "RATE_LIMIT_WINDOW_SECONDS", 60)
        self.per_endpoint = getattr(settings, "RATE_LIMIT_PER_ENDPOINT", False)

    def __call__(self, request):
        ip = request.META.get("REMOTE_ADDR", "")
        scope = request.path if self.per_endpoint else "*"
        key = f"RL:{self.window}:{self.limit}:{ip}:{scope}"

        created = cache.add(key, 1, timeout=self.window)
        if not created:
            try:
                current = cache.incr(key)
            except ValueError:
                cache.add(key, 1, timeout=self.window)
                current = 1
        else:
            current = 1

        if current > self.limit:
            return JsonResponse({"detail": "Too Many Requests"}, status=429)

        return self.get_response(request)
