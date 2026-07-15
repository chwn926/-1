"""
test_models.py

역할
------------------------------------
Pydantic 모델(models.py)의
스키마 검증이 정상적으로 동작하는지
pytest를 이용하여 테스트한다.
"""

# pytest에서 예외 발생 여부를 검사하기 위해 사용
import pytest

# Pydantic ValidationError
from pydantic import ValidationError

# 테스트할 모델 import
from models import Country, Weather, IPInfo


# =====================================================
# Country 테스트
# =====================================================

def test_country_valid():
    """
    정상적인 Country 객체 생성 테스트
    """

    country = Country(
        name="South Korea",
        capital="Seoul",
        region="Asia",
    )

    assert country.name == "South Korea"
    assert country.capital == "Seoul"
    assert country.region == "Asia"


# =====================================================
# Weather 정상 생성
# =====================================================

def test_weather_valid():
    """
    정상적인 Weather 객체 생성 테스트
    """

    weather = Weather(
        temperature=27.5,
        precipitation_probability=40,
    )

    assert weather.temperature == 27.5
    assert weather.precipitation_probability == 40


# =====================================================
# IPInfo 정상 생성
# =====================================================

def test_ipinfo_valid():
    """
    정상적인 IPInfo 객체 생성 테스트
    """

    ip = IPInfo(
        country="United States",
        city="Mountain View",
        lat=37.40,
        lon=-122.08,
    )

    assert ip.country == "United States"
    assert ip.city == "Mountain View"


# =====================================================
# Weather 온도 범위 테스트
# =====================================================

def test_temperature_too_high():
    """
    온도가 최대 범위를 초과하면
    ValidationError가 발생해야 한다.
    """

    with pytest.raises(ValidationError):

        Weather(
            temperature=100,
            precipitation_probability=30,
        )


def test_temperature_too_low():
    """
    온도가 최소 범위보다 작으면
    ValidationError가 발생해야 한다.
    """

    with pytest.raises(ValidationError):

        Weather(
            temperature=-100,
            precipitation_probability=20,
        )


# =====================================================
# 강수확률 범위 테스트
# =====================================================

def test_precipitation_probability_over():
    """
    강수확률이 100을 초과하면
    ValidationError 발생
    """

    with pytest.raises(ValidationError):

        Weather(
            temperature=20,
            precipitation_probability=150,
        )


def test_precipitation_probability_under():
    """
    강수확률이 0보다 작으면
    ValidationError 발생
    """

    with pytest.raises(ValidationError):

        Weather(
            temperature=20,
            precipitation_probability=-10,
        )


# =====================================================
# 위도 범위 테스트
# =====================================================

def test_latitude_invalid():
    """
    위도가 ±90 범위를 벗어나면
    ValidationError 발생
    """

    with pytest.raises(ValidationError):

        IPInfo(
            country="USA",
            city="New York",
            lat=120,
            lon=30,
        )


# =====================================================
# 경도 범위 테스트
# =====================================================

def test_longitude_invalid():
    """
    경도가 ±180 범위를 벗어나면
    ValidationError 발생
    """

    with pytest.raises(ValidationError):

        IPInfo(
            country="USA",
            city="New York",
            lat=40,
            lon=250,
        )