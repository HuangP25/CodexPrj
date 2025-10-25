#!/usr/bin/env python3
"""
比特幣即時價格追蹤器
使用 CoinGecko API 抓取比特幣價格
"""

import requests
import time
from datetime import datetime
import sys
import random


class BitcoinPriceTracker:
    """比特幣價格追蹤器類別"""

    def __init__(self, demo_mode=False, base_price=None):
        self.demo_mode = demo_mode
        self.base_price = base_price if base_price else 110000.00  # 模擬基礎價格（更新為11萬美金）

        # 使用多個 API 源以提高可靠性
        self.apis = [
            {
                'name': 'Coinbase',
                'url': 'https://api.coinbase.com/v2/exchange-rates',
                'parser': self._parse_coinbase
            },
            {
                'name': 'Blockchain.info',
                'url': 'https://blockchain.info/ticker',
                'parser': self._parse_blockchain
            },
            {
                'name': 'CoinCap',
                'url': 'https://api.coincap.io/v2/assets/bitcoin',
                'parser': self._parse_coincap
            }
        ]

    def _parse_coinbase(self, data):
        """解析 Coinbase API 響應"""
        if 'data' not in data or 'rates' not in data['data']:
            return None

        rates = data['data']['rates']

        # Coinbase 返回 BTC 兌換其他貨幣的匯率，需要反轉
        result = {}
        if 'USD' in rates:
            result['usd'] = 1 / float(rates['USD'])
        if 'TWD' in rates:
            result['twd'] = 1 / float(rates['TWD'])
        if 'EUR' in rates:
            result['eur'] = 1 / float(rates['EUR'])

        return result

    def _parse_blockchain(self, data):
        """解析 Blockchain.info API 響應"""
        result = {}
        if 'USD' in data:
            result['usd'] = data['USD']['last']
            result['usd_24h_change'] = data['USD'].get('24h_change', 0)
        if 'TWD' in data:
            result['twd'] = data['TWD']['last']
            result['twd_24h_change'] = data['TWD'].get('24h_change', 0)
        if 'EUR' in data:
            result['eur'] = data['EUR']['last']
            result['eur_24h_change'] = data['EUR'].get('24h_change', 0)

        return result

    def _parse_coincap(self, data):
        """解析 CoinCap API 響應"""
        if 'data' not in data:
            return None

        btc_data = data['data']
        price_usd = float(btc_data.get('priceUsd', 0))
        change_24h = float(btc_data.get('changePercent24Hr', 0))
        market_cap = float(btc_data.get('marketCapUsd', 0))

        # 使用固定匯率進行估算（實際應用中可以從其他 API 獲取即時匯率）
        usd_to_twd = 31.5  # 美元兌新台幣匯率
        usd_to_eur = 0.92  # 美元兌歐元匯率

        result = {
            'usd': price_usd,
            'usd_24h_change': change_24h,
            'twd': price_usd * usd_to_twd,
            'twd_24h_change': change_24h,
            'eur': price_usd * usd_to_eur,
            'eur_24h_change': change_24h,
            'usd_market_cap': market_cap
        }

        return result

    def _generate_demo_data(self):
        """生成模擬數據用於演示"""
        # 添加一些隨機波動
        price_change = random.uniform(-500, 500)
        self.base_price += price_change

        change_24h = random.uniform(-5, 5)

        usd_to_twd = 31.5
        usd_to_eur = 0.92

        return {
            'usd': self.base_price,
            'usd_24h_change': change_24h,
            'twd': self.base_price * usd_to_twd,
            'twd_24h_change': change_24h,
            'eur': self.base_price * usd_to_eur,
            'eur_24h_change': change_24h,
            'usd_market_cap': self.base_price * 19500000,  # 假設流通量
            'api_source': 'Demo Mode (模擬數據)'
        }

    def get_bitcoin_price(self):
        """
        抓取比特幣當前價格
        嘗試多個 API 源直到成功

        Returns:
            dict: 包含價格資訊的字典，如果所有 API 都失敗則返回 None
        """
        # 如果是演示模式，直接返回模擬數據
        if self.demo_mode:
            return self._generate_demo_data()

        for api in self.apis:
            try:
                response = requests.get(
                    api['url'],
                    params={'currency': 'BTC'} if api['name'] == 'Coinbase' else None,
                    headers={'Accept': 'application/json'},
                    timeout=10
                )
                response.raise_for_status()
                data = response.json()

                # 使用對應的解析器
                parsed_data = api['parser'](data)
                if parsed_data:
                    parsed_data['api_source'] = api['name']
                    return parsed_data

            except requests.exceptions.RequestException as e:
                print(f"⚠️  {api['name']} API 失敗，嘗試下一個... ({e})")
                continue
            except Exception as e:
                print(f"⚠️  {api['name']} 數據解析失敗: {e}")
                continue

        print("❌ 所有 API 源都失敗了")
        print("💡 提示：使用 --demo 選項來使用模擬模式")
        return None

    def format_price_display(self, price_data):
        """
        格式化價格顯示

        Args:
            price_data (dict): 價格數據

        Returns:
            str: 格式化的價格字符串
        """
        if not price_data:
            return "無法獲取價格數據"

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        api_source = price_data.get('api_source', 'Unknown')

        output = [
            "\n" + "="*60,
            f"📊 比特幣即時價格 - {timestamp}",
            f"🔌 數據來源: {api_source}",
            "="*60,
        ]

        # USD 價格
        if 'usd' in price_data:
            usd_price = price_data['usd']
            usd_change = price_data.get('usd_24h_change', 0)
            change_symbol = "📈" if usd_change > 0 else "📉"
            output.append(f"💵 美元 (USD): ${usd_price:,.2f}")
            output.append(f"   {change_symbol} 24小時變化: {usd_change:+.2f}%")

        # TWD 價格
        if 'twd' in price_data:
            twd_price = price_data['twd']
            twd_change = price_data.get('twd_24h_change', 0)
            change_symbol = "📈" if twd_change > 0 else "📉"
            output.append(f"💰 新台幣 (TWD): NT${twd_price:,.2f}")
            output.append(f"   {change_symbol} 24小時變化: {twd_change:+.2f}%")

        # EUR 價格
        if 'eur' in price_data:
            eur_price = price_data['eur']
            eur_change = price_data.get('eur_24h_change', 0)
            change_symbol = "📈" if eur_change > 0 else "📉"
            output.append(f"💶 歐元 (EUR): €{eur_price:,.2f}")
            output.append(f"   {change_symbol} 24小時變化: {eur_change:+.2f}%")

        # 市值
        if 'usd_market_cap' in price_data:
            market_cap = price_data['usd_market_cap']
            output.append(f"📊 市值: ${market_cap:,.0f}")

        output.append("="*60)

        return "\n".join(output)

    def run_once(self):
        """執行一次價格查詢"""
        print("🔍 正在獲取比特幣價格...")
        price_data = self.get_bitcoin_price()
        print(self.format_price_display(price_data))

    def run_continuously(self, interval=60):
        """
        持續追蹤價格

        Args:
            interval (int): 更新間隔（秒），預設60秒
        """
        print(f"🚀 開始即時追蹤比特幣價格（每 {interval} 秒更新）")
        print("按 Ctrl+C 停止追蹤\n")

        try:
            while True:
                price_data = self.get_bitcoin_price()
                print(self.format_price_display(price_data))

                # 倒數計時
                print(f"\n⏰ {interval} 秒後更新...", end='', flush=True)
                time.sleep(interval)

                # 清空終端（可選）
                # print("\033[2J\033[H", end='')

        except KeyboardInterrupt:
            print("\n\n👋 停止追蹤比特幣價格")
            sys.exit(0)


def main():
    """主程式"""
    # 檢查是否啟用演示模式
    demo_mode = '--demo' in sys.argv or '-d' in sys.argv
    if demo_mode:
        sys.argv = [arg for arg in sys.argv if arg not in ['--demo', '-d']]

    # 檢查是否有自訂基礎價格
    base_price = None
    if '--price' in sys.argv:
        try:
            price_index = sys.argv.index('--price')
            base_price = float(sys.argv[price_index + 1])
            sys.argv = [arg for i, arg in enumerate(sys.argv) if i not in [price_index, price_index + 1]]
        except (IndexError, ValueError):
            print("❌ 錯誤: --price 參數需要一個數字")
            sys.exit(1)

    tracker = BitcoinPriceTracker(demo_mode=demo_mode, base_price=base_price)

    if demo_mode:
        print("🎭 演示模式已啟用（使用模擬數據）\n")

    # 檢查命令行參數
    if len(sys.argv) > 1:
        if sys.argv[1] == '--once' or sys.argv[1] == '-o':
            # 只執行一次
            tracker.run_once()
        elif sys.argv[1] == '--interval' or sys.argv[1] == '-i':
            # 自訂更新間隔
            try:
                interval = int(sys.argv[2]) if len(sys.argv) > 2 else 60
                tracker.run_continuously(interval)
            except ValueError:
                print("❌ 錯誤: 間隔時間必須是整數")
                sys.exit(1)
        elif sys.argv[1] == '--help' or sys.argv[1] == '-h':
            print("""
比特幣即時價格追蹤器

使用方法:
    python bitcoin_tracker.py                    # 持續追蹤（預設60秒更新）
    python bitcoin_tracker.py --once             # 只查詢一次
    python bitcoin_tracker.py --interval 30      # 自訂更新間隔（秒）
    python bitcoin_tracker.py --demo             # 使用模擬數據（演示模式）
    python bitcoin_tracker.py --demo --price 110000  # 使用自訂基礎價格
    python bitcoin_tracker.py --help             # 顯示幫助訊息

選項:
    -o, --once              只查詢一次價格
    -i, --interval <秒數>   設定更新間隔（秒）
    -d, --demo              使用模擬數據（當 API 無法訪問時）
    --price <價格>          設定演示模式的基礎價格（美元）
    -h, --help              顯示此幫助訊息
            """)
            sys.exit(0)
        else:
            print(f"❌ 未知選項: {sys.argv[1]}")
            print("使用 --help 查看幫助")
            sys.exit(1)
    else:
        # 預設：持續追蹤
        tracker.run_continuously()


if __name__ == "__main__":
    main()
