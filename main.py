"""
main.py

역할
---------------------------------------------
1. API 3개를 동시에 수집
2. Pydantic 스키마 검증
3. CSV 저장
4. Parquet 저장
5. 저장/읽기 시간 비교
"""

# asyncio 프로그램 실행을 위해 import
import asyncio

# API 호출 함수
from api_client import fetch_all

# Pydantic 모델
from models import Country
from models import Weather
from models import IPInfo

# 저장 모듈
from storage import save_all


# ====================================================
# 전체 파이프라인
# ====================================================

async def main():
    """
    프로젝트의 전체 실행 함수
    """

    print("=" * 60)
    print("1. API 데이터 수집")
    print("=" * 60)

    # ------------------------------------------------
    # asyncio.gather()를 이용하여
    # 3개의 API를 동시에 호출
    # ------------------------------------------------
    country_json, weather_json, ip_json = await fetch_all()

    print("API 수집 완료!\n")

    print("=" * 60)
    print("2. Pydantic 스키마 검증")
    print("=" * 60)

    # ------------------------------------------------
    # 국가 정보 검증
    # ------------------------------------------------
    country = Country(
        name=country_json["name"],
        capital=country_json["capital"],
        region=country_json["region"],
    )

    # ------------------------------------------------
    # 날씨 정보 검증
    # 첫 번째 시간대 데이터만 사용
    # ------------------------------------------------
    weather = Weather(
        temperature=weather_json["hourly"]["temperature_2m"][0],
        precipitation_probability=weather_json["hourly"][
            "precipitation_probability"
        ][0],
    )

    # ------------------------------------------------
    # IP 정보 검증
    # ------------------------------------------------
    ip = IPInfo(
        country=ip_json["country"],
        city=ip_json["city"],
        lat=ip_json["lat"],
        lon=ip_json["lon"],
    )

    print("스키마 검증 완료!\n")

    print("=" * 60)
    print("검증된 데이터")
    print("=" * 60)

    print(country)
    print()
    print(weather)
    print()
    print(ip)

    print("\n")

    print("=" * 60)
    print("3. CSV / Parquet 저장")
    print("=" * 60)

    # ------------------------------------------------
    # CSV 저장
    # Parquet 저장
    # 읽기/쓰기 시간 비교
    # ------------------------------------------------
    save_all(
        country,
        weather,
        ip,
    )

    print("\n")

    print("=" * 60)
    print("프로젝트 완료")
    print("=" * 60)


# ====================================================
# 프로그램 시작
# ====================================================

if __name__ == "__main__":

    # asyncio 이벤트 루프 시작
    asyncio.run(main())