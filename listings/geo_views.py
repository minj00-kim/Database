# listings/geo_views.py
import requests
from django.conf import settings
from django.http import JsonResponse
from django.views.decorators.http import require_GET


@require_GET
def geocode_address(request):
    """
    GET /listings/api/geocode/?address=주소
    응답: {"lat": 37.xxx, "lng": 126.xxx} 또는 {"error": "..."}
    """
    try:
        address = request.GET.get("address")
        if not address:
            return JsonResponse({"error": "address parameter is required"}, status=400)

        # settings 에 REST 키가 있는지 확인
        rest_key = getattr(settings, "KAKAO_REST_API_KEY", None)
        if not rest_key:
            return JsonResponse({"error": "KAKAO_REST_API_KEY not set in settings"}, status=500)

        url = "https://dapi.kakao.com/v2/local/search/address.json"
        headers = {
            "Authorization": f"KakaoAK {rest_key}",
        }
        params = {"query": address}

        res = requests.get(url, headers=headers, params=params, timeout=5)

        # 카카오가 200이 아니면 그대로 상태/본문 내려주기
        if res.status_code != 200:
            return JsonResponse(
                {
                    "error": "kakao api error",
                    "status": res.status_code,
                    "body": res.text,
                },
                status=res.status_code,
            )

        data = res.json()
        documents = data.get("documents", [])
        if not documents:
            return JsonResponse({"error": "no result"}, status=404)

        doc = documents[0]
        lng = float(doc["x"])  # 경도
        lat = float(doc["y"])  # 위도

        return JsonResponse({"lat": lat, "lng": lng})

    except Exception as e:
        # 어떤 예외가 나든 여기서 잡고 500 + 메세지 반환
        return JsonResponse({"error": f"server exception: {e}"}, status=500)
