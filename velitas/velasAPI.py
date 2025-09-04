from fastapi import FastAPI
import ccxt
import pandas as pd

app = FastAPI()

@app.get("/descargar_data/")
async def descargar_data():
    exchange = ccxt.binance()
    ohlcv = exchange.fetch_ohlcv('BTC/USDT', timeframe='5m', limit=1000)
    df = pd.DataFrame(ohlcv, columns=['timestamp', 'open', 'high', 'low', 'close', 'volume'])
    df['timestamp'] = pd.to_datetime(df['timestamp'], unit='ms')
    df.to_csv("BTCUSDT_5m.csv", index=False)
    return {"mensaje": "Archivo BTCUSDT_5m.csv guardado correctamente"}

# Para correr la API, ejecuta: uvicorn nombre_de_tu_archivo:app
