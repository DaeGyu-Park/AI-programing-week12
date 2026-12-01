import pandas as pd
df = pd .read_csv("scores_2026.csv")

def 정제(df):
    cleaned_df = df.copy()

    # 점수가 비어 있는 행을 제외한다.
    cleaned_df = cleaned_df.dropna(subset=["점수"])
    print(f"빈 점수 제외 후 행 수: {len(cleaned_df)}")

    # 다섯 열의 값이 모두 같은 중복 행을 제거한다.
    cleaned_df = cleaned_df.drop_duplicates()
    print(f"중복 행 제외 후 행 수: {len(cleaned_df)}")

    # 반과 과목의 앞뒤 공백을 제거한다.
    cleaned_df["반"] = cleaned_df["반"].str.strip()
    cleaned_df["과목"] = cleaned_df["과목"].str.strip()
    print(f"공백 정리 후 행 수: {len(cleaned_df)}")

    # 0~100 사이의 정숫값이 아닌 점수 행을 제외한다.
    scores = pd.to_numeric(cleaned_df["점수"], errors="coerce")
    valid_scores = scores.notna() & scores.between(0, 100) & scores.mod(1).eq(0)
    cleaned_df = cleaned_df.loc[valid_scores].copy()
    cleaned_df["점수"] = scores.loc[valid_scores].astype(int)
    print(f"유효하지 않은 점수 제외 후 행 수: {len(cleaned_df)}")

    return cleaned_df


def 반별평균(df):
    반별통계 = df.groupby("반")["점수"].agg(["count", "mean", "median", "max"]).round(2)
    print(반별통계)
    return 반별통계["mean"]


정제된_df = 정제(df)
print('\n정제')
print(정제된_df.head())
print( 정제된_df['반'].unique())
print( 정제된_df['과목'].unique())
print('\n필터링')
수학_df = 정제된_df[정제된_df["과목"] == "수학"]
print(f"수학 행 수: {len(수학_df)}")

응용_df = 정제된_df[(정제된_df["반"] == "1반") & (정제된_df["점수"] >= 90)]
print(f"1반 90점 이상 행 수: {len(응용_df)}")

print('\n그룹화')
반별_평균 = 정제된_df.groupby("반")["점수"].mean()
print("반별 점수 평균:")
print(반별_평균)

과목_반별_평균 = 정제된_df.groupby(["과목", "반"])["점수"].mean()
print("과목과 반별 점수 평균:")
print(과목_반별_평균)

print('\n통계')
반별_평균값 = 반별평균(정제된_df)
print('\n검증')
print(정제된_df.groupby("반")["점수"].sum().sum())
print(정제된_df["점수"].sum())

print(정제된_df.groupby("반")["점수"].count().sum())
print(len   (정제된_df))