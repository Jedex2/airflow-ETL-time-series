import pandas as pd
from prophet import Prophet

def forecast_7days(**kwargs):
    print("📈 Starting Prophet forecast ...")

    # 1) ดึง XCom จาก task "transform"
    ti = kwargs["ti"]
    data = ti.xcom_pull(task_ids="transform")

    if not data:
        raise ValueError("❌ No data received from transform task!")

    # 2) แปลงกลับเป็น DataFrame
    df = pd.DataFrame(data)

    # 3) แปลง column ds กลับเป็น datetime
    df["ds"] = pd.to_datetime(df["ds"])
    df["y"] = pd.to_numeric(df["y"], errors="coerce")

    print("📊 Data received for forecast:")
    print(df.head())

    # 4) Train Prophet model
    model = Prophet(daily_seasonality=True)
    model.fit(df)

    # 5) สร้างช่วงเวลา 7 วันถัดไป
    future = model.make_future_dataframe(periods=7)
    forecast = model.predict(future)

    # 6) Log ผลลัพธ์
    print("✅ Forecasted values (last 10 rows):")
    print(forecast[["ds", "yhat", "yhat_lower", "yhat_upper"]].tail(10))

    # 7) return เฉพาะ 7 วันถัดไป
    result = forecast[["ds", "yhat"]].tail(7).copy()
    result["ds"] = result["ds"].astype(str)  # ✅ serialize ได้
    return result.to_dict(orient="records")
