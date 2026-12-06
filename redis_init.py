from redis.asyncio import Redis, ConnectionPool
import os

redis_host = os.environ.get('REDIS_HOST', 'localhost')

pool = ConnectionPool(host=redis_host, port=6379, db=0)

async def get_redis():
    redis = Redis(connection_pool=pool)
    return redis