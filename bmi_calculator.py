#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
BMI (Body Mass Index) 計算器

此程式可以計算身體質量指數（BMI）並提供健康建議。
BMI 計算公式：BMI = 體重（公斤）/ 身高（公尺）的平方
"""


def calculate_bmi(weight, height):
    """
    計算 BMI 值

    參數:
        weight (float): 體重，單位為公斤
        height (float): 身高，單位為公尺

    返回:
        float: BMI 值
    """
    if height <= 0 or weight <= 0:
        raise ValueError("體重和身高必須大於 0")

    bmi = weight / (height ** 2)
    return round(bmi, 2)


def get_bmi_category(bmi):
    """
    根據 BMI 值判斷健康狀況分類

    參數:
        bmi (float): BMI 值

    返回:
        str: 健康狀況分類
    """
    if bmi < 18.5:
        return "體重過輕"
    elif 18.5 <= bmi < 24:
        return "正常範圍"
    elif 24 <= bmi < 27:
        return "過重"
    elif 27 <= bmi < 30:
        return "輕度肥胖"
    elif 30 <= bmi < 35:
        return "中度肥胖"
    else:
        return "重度肥胖"


def get_health_advice(category):
    """
    根據健康狀況分類提供建議

    參數:
        category (str): 健康狀況分類

    返回:
        str: 健康建議
    """
    advice = {
        "體重過輕": "建議增加營養攝取，適度運動以增加肌肉量。",
        "正常範圍": "請繼續保持健康的飲食和運動習慣！",
        "過重": "建議控制飲食並增加運動量。",
        "輕度肥胖": "建議諮詢營養師，制定減重計畫。",
        "中度肥胖": "建議尋求專業醫療協助，改善生活方式。",
        "重度肥胖": "強烈建議就醫檢查，並在醫師指導下進行減重。"
    }
    return advice.get(category, "請諮詢專業醫療人員。")


def main():
    """
    主程式
    """
    print("=" * 50)
    print("歡迎使用 BMI 計算器".center(46))
    print("=" * 50)
    print()

    try:
        # 輸入體重
        weight = float(input("請輸入您的體重（公斤）："))

        # 輸入身高
        height_input = float(input("請輸入您的身高（公分）："))

        # 如果輸入的是公分，轉換為公尺
        if height_input > 3:  # 假設輸入的是公分
            height = height_input / 100
        else:  # 假設輸入的是公尺
            height = height_input

        # 計算 BMI
        bmi = calculate_bmi(weight, height)

        # 取得健康狀況分類
        category = get_bmi_category(bmi)

        # 取得健康建議
        advice = get_health_advice(category)

        # 顯示結果
        print()
        print("=" * 50)
        print("計算結果".center(46))
        print("=" * 50)
        print(f"體重：{weight} 公斤")
        print(f"身高：{height * 100} 公分 ({height} 公尺)")
        print(f"BMI 值：{bmi}")
        print(f"健康狀況：{category}")
        print(f"建議：{advice}")
        print("=" * 50)
        print()

        # 顯示 BMI 標準範圍參考表
        print("BMI 標準範圍參考表：")
        print("-" * 50)
        print("BMI < 18.5          體重過輕")
        print("18.5 ≤ BMI < 24     正常範圍")
        print("24 ≤ BMI < 27       過重")
        print("27 ≤ BMI < 30       輕度肥胖")
        print("30 ≤ BMI < 35       中度肥胖")
        print("BMI ≥ 35            重度肥胖")
        print("-" * 50)

    except ValueError as e:
        if "could not convert" in str(e):
            print("\n錯誤：請輸入有效的數字！")
        else:
            print(f"\n錯誤：{e}")
    except Exception as e:
        print(f"\n發生未預期的錯誤：{e}")


if __name__ == "__main__":
    main()
