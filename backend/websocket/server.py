import asyncio
# Testing Save Feature
# jhan 
from websockets.asyncio.server import serve
from backend.sync.code_sync import CodeSync

connected_clients = set()
code_sync = CodeSync()

async def handler(websocket):
    print("✅ Client Connected")
    connected_clients.add(websocket)

    try:
        async for message in websocket:
            print(f"Received: {message}")
            
            code_sync.update_code(message)

            print("Current Shared Code:")
            print(code_sync.get_code())

            print(f"Connected Clients: {len(connected_clients)}")

            for client in connected_clients.copy():
                print("Sending message...")

                if client != websocket:
                    await client.send(code_sync.get_code())
                    print("✅ Message sent")

    except Exception as e:
        print("Error:", e)

    finally:
        connected_clients.discard(websocket)
        print("❌ Client Disconnected")


async def main():
    print("🚀 Server Started on ws://localhost:8765")

    async with serve(handler, "localhost", 8765):
        await asyncio.Future()


if __name__ == "__main__":
    asyncio.run(main())