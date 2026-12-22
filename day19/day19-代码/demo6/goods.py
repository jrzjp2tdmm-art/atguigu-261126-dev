"""
    商品模块 用于编写商品相关的功能 比如 商品库存查询 商品详情等等
"""

from fastapi import APIRouter

goods_router = APIRouter(prefix="/goods" , tags=["商品模块"])

@goods_router.get("/info/{goods_id}")
def info(goods_id : int):
    return {f"id为{goods_id}" : "商品详情"}


@goods_router.get("/count/{goods_id}")
def count(goods_id : int):
    return {f"id为{goods_id}" : "商品库存"}