"""
models.py

역할
- API에서 수집한 JSON 데이터의 스키마(구조)를 정의
- Pydantic v2를 이용하여 데이터 타입과 범위를 검증
"""

# Pydantic의 BaseModel과 Field를 가져온다.
# BaseModel : 데이터 모델(스키마) 생성
# Field : 값의 범위 및 조건 설정
from pydantic import BaseModel, Field


# ============================================================
# 국가 정보 모델
# ============================================================
class Country(BaseModel):
    """
    대한민국 국가 정보 모델

    countries.dev API에서 필요한 데이터만 저장한다.
    """

    # 국가 이름
    name: str

    # 수도
    capital: str

    # 지역(대륙)
    region: str


# ============================================================
# 날씨 정보 모델
# ============================================================
class Weather(BaseModel):
    """
    서울 날씨 정보 모델

    Open-Meteo API에서 필요한 데이터만 저장한다.
    """

    # 기온(℃)
    # ge : 최소값(Greater than or Equal)
    # le : 최대값(Less than or Equal)
    temperature: float = Field(
        ...,
        ge=-50,
        le=60,
        description="현재 기온(℃)"
    )

    # 강수확률(%)
    precipitation_probability: int = Field(
        ...,
        ge=0,
        le=100,
        description="강수확률(%)"
    )


# ============================================================
# IP 정보 모델
# ============================================================
class IPInfo(BaseModel):
    """
    IP 주소 정보 모델

    ip-api.com에서 필요한 데이터만 저장한다.
    """

    # 국가명
    country: str

    # 도시명
    city: str

    # 위도
    lat: float = Field(
        ...,
        ge=-90,
        le=90,
        description="위도"
    )

    # 경도
    lon: float = Field(
        ...,
        ge=-180,
        le=180,
        description="경도"
    )