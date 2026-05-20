import asyncio
import httpx
from faker import Faker

URL = "http://localhost:8000/add"

fake = Faker()

names = [fake.name() for _ in range(500)]


async def make_request(client, name):
    response = await client.post(URL, json={"name": name})
    print(response)
    return response.json()


async def main():
    global names
    async with httpx.AsyncClient() as client:
        tasks = [make_request(client, name) for name in names]

        response = await asyncio.gather(*tasks)

        print(response)


asyncio.run(main())


# import asyncio
# import httpx
# from faker import Faker

# fake = Faker()
# URL = "http://localhost:8000/work"

# CONCURRENCY = 100

# async def call(client):
#     return await client.post(URL)

# async def main():
#     async with httpx.AsyncClient(timeout=None) as client:
#         tasks = [call(client) for _ in range(CONCURRENCY)]
#         results = await asyncio.gather(*tasks, return_exceptions=True)

#         success = sum(1 for r in results if not isinstance(r, Exception))
#         print("success:", success)

# asyncio.run(main())
