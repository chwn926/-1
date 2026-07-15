"""
api_client.py

역할:
- 비동기(async) 방식으로 3개의 API를 동시에 호출
- asyncio.gather()를 이용하여 병렬 요청 수행
- 각 API의 JSON 데이터를 반환
"""

import asyncio
import httpx

# ==========================
# API URL 정의
# ==========================

# 대한민국 국가 정보 API
COUNTRY_URL = "https://countries.dev/alpha/KOR"

# 서울 3일 시간대별 날씨 API
WEATHER_URL = (
    "https://api.open-meteo.com/v1/forecast"
    "?latitude=37.5665"
    "&longitude=126.9780"
    "&hourly=temperature_2m,precipitation_probability"
    "&forecast_days=3"
    "&timezone=Asia/Seoul"
)

# IP 주소 정보 API
IP_URL = "http://ip-api.com/json/8.8.8.8"


# ==========================
# 단일 API 요청 함수
# ==========================
async def fetch_json(client: httpx.AsyncClient, url: str) -> dict:
    """
    하나의 API에 GET 요청을 보내고
    JSON 데이터를 반환하는 함수
    """

    # 비동기 GET 요청
    response = await client.get(url)

    # HTTP 오류(404, 500 등)가 발생하면 예외 발생
    response.raise_for_status()

    # JSON 데이터를 dict 형태로 반환
    return response.json()


# ==========================
# 3개의 API를 동시에 호출
# ==========================
async def fetch_all():
    """
    asyncio.gather()를 이용하여
    3개의 API를 동시에 호출한다.

    Returns
    -------
    tuple
        (country_json, weather_json, ip_json)
    """

    # AsyncClient 생성
    async with httpx.AsyncClient(timeout=10.0) as client:

        # 동시에 실행할 작업(Task) 생성
        tasks = [
            fetch_json(client, COUNTRY_URL),
            fetch_json(client, WEATHER_URL),
            fetch_json(client, IP_URL),
        ]

        # 3개의 API를 동시에 실행
        country_json, weather_json, ip_json = await asyncio.gather(*tasks)

        # 결과 반환
        return country_json, weather_json, ip_json


# ==========================
# 테스트용 실행 코드
# ==========================
if __name__ == "__main__":

    country, weather, ip = asyncio.run(fetch_all())

    print("===== 국가 정보 =====")
    print(country)

    print("\n===== 날씨 정보 =====")
    print(weather)

    print("\n===== IP 정보 =====")
    print(ip)