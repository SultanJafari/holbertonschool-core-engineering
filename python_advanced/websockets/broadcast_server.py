#!/usr/bin/env python3

import asyncio
import websockets
from websockets.exceptions import ConnectionClosed


connected_clients = set()


async def connection_handler(websocket):
    connected_clients.add(websocket)

    try:
        async for message in websocket:
            broadcast_message = f"B:{message}"

            for client in connected_clients.copy():
                try:
                    await client.send(broadcast_message)
                except ConnectionClosed:
                    connected_clients.discard(client)

    except ConnectionClosed:
        pass

    finally:
        connected_clients.discard(websocket)


async def main():
    async with websockets.serve(
        connection_handler,
        "127.0.0.1",
        8765
    ):
        await asyncio.Future()


if __name__ == "__main__":
    asyncio.run(main())
