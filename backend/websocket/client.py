import asyncio
from websockets.asyncio.client import connect


async def receive(ws):
    while True:
        try:
            msg = await ws.recv()
            print(f"\n========================")
            print(f"📩 Received: {msg}")
            print(f"========================")
        except Exception as e:
            print("Receive Error:", e)
            break


async def send(ws):
    while True:
        try:
            text = await asyncio.to_thread(input, "You: ")
            await ws.send(text)
        except Exception as e:
            print("Send Error:", e)
            break


async def main():
    async with connect("ws://localhost:8765") as ws:
        print("✅ Connected to Server")

        await asyncio.gather(
            receive(ws),
            send(ws)
        )


if __name__ == "__main__":
    asyncio.run(main())