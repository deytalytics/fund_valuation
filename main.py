"""Plot 7 major indices vs their 200-day moving average over the last 10 years.

Setup:  pip install yfinance matplotlib pandas
Run:    python index_vs_200dma.py
"""
import pandas as pd
import yfinance as yf
import matplotlib.pyplot as plt

INDICES = {
    "DJIA": "^DJI",
    "Nasdaq Composite": "^IXIC",
    "S&P 500": "^GSPC",
    "FTSE 100": "^FTSE",
    "CAC 40": "^FCHI",
    "DAX": "^GDAXI",
    "Nikkei 225": "^N225",
}

end = pd.Timestamp.today().normalize()
start = end - pd.DateOffset(years=10) - pd.DateOffset(days=300)  # buffer for the MA warm-up
cutoff = end - pd.DateOffset(years=10)

fig, axes = plt.subplots(4, 2, figsize=(14, 16), sharex=False)
axes = axes.flatten()

for ax, (name, ticker) in zip(axes, INDICES.items()):
    px = yf.download(ticker, start=start, end=end, auto_adjust=True, progress=False)["Close"]
    px = px.squeeze().dropna()
    ma = px.rolling(200).mean()
    px, ma = px[px.index >= cutoff], ma[ma.index >= cutoff]

    ax.plot(px.index, px, lw=1, label="Price", color="#1f77b4")
    ax.plot(ma.index, ma, lw=1.4, label="200-day MA", color="#d62728")
    ax.fill_between(px.index, px, ma, where=px >= ma, alpha=0.12, color="green")
    ax.fill_between(px.index, px, ma, where=px < ma, alpha=0.15, color="red")
    pct = (px.iloc[-1] / ma.iloc[-1] - 1) * 100
    ax.set_title(f"{name} ({pct:+.1f}% vs 200DMA)")
    ax.grid(alpha=0.3)
    ax.legend(loc="upper left", fontsize=8)

for ax in axes[len(INDICES):]:
    ax.axis("off")

fig.suptitle("Index price vs 200-day moving average (10 years)", fontsize=15)
fig.tight_layout()
fig.savefig("indices_vs_200dma.png", dpi=150)
plt.show()