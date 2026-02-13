# -*- coding: utf-8 -*-
"""测试搜索联想功能"""

import requests
import config

def test_csqaq_api():
    """直接测试 CSQAQ API"""
    url = 'https://api.csqaq.com/api/v1/search/suggest'
    headers = {'ApiToken': config.CSQAQ_API_KEY}

    test_keywords = ['高达', '龙狙', '总监', '天禄', '酒精']

    for keyword in test_keywords:
        params = {'text': keyword}
        response = requests.get(url, headers=headers, params=params, timeout=10)

        print(f"=== 搜索: {keyword} ===")
        print(f"状态码: {response.status_code}")

        if response.status_code == 200:
            data = response.json()
            print(f"Code: {data.get('code')}")
            print(f"Msg: {data.get('msg')}")
            if data.get('data'):
                for item in data['data'][:3]:  # 只显示前3个
                    print(f"  - ID: {item.get('id')}, 名称: {item.get('value')}")
            else:
                print("  无结果")
        else:
            print(f"错误: {response.text}")
        print()

def test_our_api():
    """测试我们的 API 接口"""
    base_url = 'http://localhost:8000'
    test_keywords = ['高达', '龙狙', '总监']

    for keyword in test_keywords:
        url = f"{base_url}/api/search/suggest?text={keyword}"
        response = requests.get(url, timeout=10)

        print(f"=== 通过我们的 API 搜索: {keyword} ===")
        print(f"状态码: {response.status_code}")

        if response.status_code == 200:
            data = response.json()
            print(f"Success: {data.get('success')}")
            if data.get('data'):
                print(f"找到 {len(data['data'])} 个结果")
                for item in data['data'][:3]:
                    print(f"  - ID: {item.get('id')}, 名称: {item.get('value')}")
            else:
                print("  无结果")
        else:
            print(f"错误: {response.text}")
        print()

if __name__ == '__main__':
    print("=" * 60)
    print("测试 CSQAQ 原生 API")
    print("=" * 60)
    test_csqaq_api()

    print("\n" + "=" * 60)
    print("测试我们的 API 接口")
    print("=" * 60)
    try:
        test_our_api()
    except Exception as e:
        print(f"测试失败: {e}")
