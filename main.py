"""Yahoo Finance API 示例（Yahoo Finance API in Python）。

  python main.py quote AAPL                            # 报价与基本面 / quote
  python main.py history AAPL --out history.csv        # 历史行情 / price history
  python main.py financials AAPL --out financials.json # 财务报表 / financials
  python main.py news AAPL --out news.csv              # 个股新闻 / news
  python main.py analyst AAPL                          # 分析师评级 / analyst ratings
"""
import argparse

from everyinfra import fetch, report


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    q = sub.add_parser("quote", help="报价与基本面 / quote and fundamentals")
    q.add_argument("keyword")
    h = sub.add_parser("history", help="历史行情 / price history (OHLCV)")
    h.add_argument("keyword")
    h.add_argument("--period", help="时间范围 / period")
    h.add_argument("--interval", help="K 线间隔 / bar interval")
    f = sub.add_parser("financials", help="财务报表 / financial statements")
    f.add_argument("keyword")
    n = sub.add_parser("news", help="个股新闻 / news for a ticker")
    n.add_argument("keyword")
    an = sub.add_parser("analyst", help="分析师评级 / analyst ratings")
    an.add_argument("keyword")
    for x in (q, h, f, n, an):
        x.add_argument("--out", help="存成 .csv 或 .json / write .csv or .json")
    a = p.parse_args()

    if a.cmd == "quote":
        rows, charged = fetch("search", {"keyword": a.keyword})
    elif a.cmd == "history":
        params = {"keyword": a.keyword, **({"period": a.period} if a.period else {}), **({"interval": a.interval} if a.interval else {})}
        rows, charged = fetch("history", params)
    elif a.cmd == "financials":
        rows, charged = fetch("financials", {"keyword": a.keyword})
    elif a.cmd == "news":
        rows, charged = fetch("news", {"keyword": a.keyword})
    else:
        rows, charged = fetch("analyst", {"keyword": a.keyword})
    report(rows, charged, a.out)


if __name__ == "__main__":
    main()
