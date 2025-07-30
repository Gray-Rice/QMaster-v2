import redis
import logging
from functools import wraps
from flask import request
import time
import json

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Redis connection
rdb = None
redis_available = False

def init_redis(host='localhost', port=6379, db=0, password=None, timeout=5):
    global rdb, redis_available
    
    try:
        rdb = redis.StrictRedis(
            host=host, 
            port=port, 
            db=db, 
            password=password,
            decode_responses=True,
            socket_connect_timeout=timeout,
            socket_timeout=timeout
        )
        rdb.ping()
        redis_available = True
        logger.info("Redis connection established successfully")
    except Exception as e:
        redis_available = False
        logger.warning(f"Redis connection failed: {e}")
    
    return rdb

def redis_cache(expire=600):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            if not redis_available or not rdb:
                return func(*args, **kwargs)
            
            try:
                key = request.path
            except Exception:
                return func(*args, **kwargs)

            try:
                if rdb.exists(key):
                    cached_data = rdb.get(key)
                    if cached_data:
                        logger.info(f"CACHE HIT: {key}")
                        return json.loads(cached_data)
            except Exception as e:
                logger.error(f"Cache GET error: {e}")
                pass

            logger.info(f"CACHE MISS: {key}")
            
            try:
                response = func(*args, **kwargs)
                if rdb:
                    rdb.setex(key, expire, json.dumps(response))
                    logger.info(f"CACHE SET: {key}")
                return response
            except Exception as e:
                logger.error(f"Function execution error: {e}")
                raise
        return wrapper
    return decorator

def rate_limit(limit=100, window=60):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            if not redis_available or not rdb:
                return func(*args, **kwargs)
            
            try:
                if request:
                    ip = request.remote_addr or 'unknown'
                    endpoint = request.endpoint or func.__name__
                    key = f"rate:{ip}:{endpoint}"
                else:
                    key = f"rate:unknown:{func.__name__}"
            except Exception:
                return func(*args, **kwargs)

            try:
                current = rdb.get(key)
                
                if current and int(current) >= limit:
                    logger.warning(f"RATE LIMIT EXCEEDED: {key}")
                    # Make sure to return a proper response that won't interfere with caching
                    response = {"error": "Rate limit exceeded"}, 429
                    return response
                
                pipe = rdb.pipeline()
                pipe.incr(key, 1)
                pipe.expire(key, window)
                pipe.execute()
                logger.info(f"RATE LIMIT: {key} = {int(current or 0) + 1}")
                
            except Exception as e:
                logger.error(f"Rate limit error: {e}")
                pass

            return func(*args, **kwargs)
        return wrapper
    return decorator

def inval_cache(endpoint):
    pattern = f"*/api/{endpoint}*"
    if not redis_available or not rdb:
        return 0
    
    try:
        keys = rdb.keys(pattern)
        if keys:
            result = rdb.delete(*keys)
            logger.info(f"Cache invalidated: {len(keys)} keys matching '{pattern}'")
            return result
    except Exception as e:
        logger.error(f"Cache invalidation error: {e}")
    return 0

def flush_cache():
    if not redis_available or not rdb:
        return 0
    
    try:
        rdb.flushdb()
        logger.info(" Cache cleared")
    except Exception as e:
        logger.error(f"Cache invalidation error: {e}")
    return 0