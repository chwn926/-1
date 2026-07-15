"""
storage.py

역할
---------------------------------------
1. 검증(Pydantic)된 데이터를 DataFrame으로 변환
2. CSV 파일 저장
3. Parquet 파일 저장
4. CSV 읽기
5. Parquet 읽기
6. 읽기/쓰기 시간 측정
"""

# 시간 측정을 위한 모듈
import time

# 데이터프레임 생성을 위한 라이브러리
import pandas as pd

# =====================================================
# Pydantic 모델 → DataFrame 변환
# =====================================================

def create_dataframe(country, weather, ip):
    """
    Pydantic 모델 객체를 Pandas DataFrame으로 변환

    Parameters
    ----------
    country : Country
    weather : Weather
    ip : IPInfo

    Returns
    -------
    pd.DataFrame
    """

    # 하나의 레코드를 Dictionary 형태로 생성
    data = [
        {
            "country_name": country.name,
            "capital": country.capital,
            "region": country.region,
            "temperature": weather.temperature,
            "precipitation_probability": weather.precipitation_probability,
            "ip_country": ip.country,
            "city": ip.city,
            "latitude": ip.lat,
            "longitude": ip.lon,
        }
    ]

    # DataFrame 생성
    df = pd.DataFrame(data)

    return df


# =====================================================
# CSV 저장
# =====================================================

def save_csv(df, filename="data.csv"):
    """
    DataFrame을 CSV로 저장하고 저장 시간을 반환
    """

    # 저장 시작 시간
    start = time.perf_counter()

    # CSV 저장
    df.to_csv(
        filename,
        index=False,
        encoding="utf-8",
    )

    # 저장 종료 시간
    end = time.perf_counter()

    # 걸린 시간 반환
    return end - start


# =====================================================
# CSV 읽기
# =====================================================

def read_csv(filename="data.csv"):
    """
    CSV를 읽고
    DataFrame과 읽기 시간을 반환
    """

    start = time.perf_counter()

    df = pd.read_csv(filename)

    end = time.perf_counter()

    return df, end - start


# =====================================================
# Parquet 저장
# =====================================================

def save_parquet(df, filename="data.parquet"):
    """
    DataFrame을 Parquet로 저장하고
    저장 시간을 반환
    """

    start = time.perf_counter()

    df.to_parquet(
        filename,
        index=False,
    )

    end = time.perf_counter()

    return end - start


# =====================================================
# Parquet 읽기
# =====================================================

def read_parquet(filename="data.parquet"):
    """
    Parquet 파일을 읽고
    DataFrame과 읽기 시간을 반환
    """

    start = time.perf_counter()

    df = pd.read_parquet(filename)

    end = time.perf_counter()

    return df, end - start


# =====================================================
# 성능 비교 출력
# =====================================================

def print_performance(
    csv_write,
    csv_read,
    parquet_write,
    parquet_read,
):
    """
    CSV와 Parquet의
    읽기/쓰기 시간을 출력
    """

    print("\n==============================")
    print(" 저장/읽기 성능 비교")
    print("==============================")

    print(f"CSV 저장 시간      : {csv_write:.6f}초")
    print(f"CSV 읽기 시간      : {csv_read:.6f}초")

    print()

    print(f"Parquet 저장 시간  : {parquet_write:.6f}초")
    print(f"Parquet 읽기 시간  : {parquet_read:.6f}초")


# =====================================================
# 전체 저장 과정 실행
# =====================================================

def save_all(country, weather, ip):
    """
    전체 저장 파이프라인

    1. DataFrame 생성
    2. CSV 저장
    3. CSV 읽기
    4. Parquet 저장
    5. Parquet 읽기
    6. 성능 출력
    """

    # DataFrame 생성
    df = create_dataframe(
        country,
        weather,
        ip,
    )

    # CSV 저장
    csv_write = save_csv(df)

    # CSV 읽기
    csv_df, csv_read = read_csv()

    # Parquet 저장
    parquet_write = save_parquet(df)

    # Parquet 읽기
    parquet_df, parquet_read = read_parquet()

    # 성능 출력
    print_performance(
        csv_write,
        csv_read,
        parquet_write,
        parquet_read,
    )

    # 필요하면 읽어온 DataFrame 반환
    return csv_df, parquet_df