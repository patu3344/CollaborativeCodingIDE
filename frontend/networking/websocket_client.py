import asyncio
import threading

from websockets.asyncio.client import connect


class WebSocketClient:

    def __init__(self):

        self.websocket = None
        self.loop = asyncio.new_event_loop()

        self.on_message = None

        threading.Thread(
            target=self.run_loop,
            daemon=True
        ).start()

    def run_loop(self):

        asyncio.set_event_loop(self.loop)
        self.loop.run_forever()

    async def connect(self):

        self.websocket = await connect("ws://localhost:8765")

        print("✅ Connected to Collaboration Server")

        asyncio.create_task(self.receive())

    def connect_to_server(self):

        asyncio.run_coroutine_threadsafe(
            self.connect(),
            self.loop
        )

    async def send(self, text):

        if self.websocket:
            await self.websocket.send(text)

    def send_code(self, text):

        asyncio.run_coroutine_threadsafe(
            self.send(text),
            self.loop
        )

    async def receive(self):

        while True:

            try:

                message = await self.websocket.recv()

                print("📩 Received:", message)

                if self.on_message:
                    self.on_message(message)

            except Exception as e:

                print("Receive Error:", e)
                break