# # def test(a,b):
# #     return a+b
# # lst = [1,2]
# # test1 = test(*lst)
# # print(test1)
# # d = {"a":10, "b":20}
# # test2 = test(**d)
# # print(test2)
# #
# # def func(a: int, *, b: int) -> None:
# #     pass
# # func(1,b=2)
# #
# # def get():
# #     return 1, 2
# # a, b = get()
# # print(a, b)
# #
# # for i in range(10):
# #     for j in range(10):
# #         print(i,"*",j ," = " ,i*j,end="")
# #     print()
# # # 九九乘法表
# # for i in range(1,10):
# #     for j in range(1,i+1):
# #         print(i,"*",j ," = " ,i*j, end=" ")
# #     print()
# #
# # def digui(a):
# #     if a == 1:
# #         return 1
# #     else:
# #         return a * digui(a-1)
# #
# #
# # n = digui(5)
# # print(n)
# i = 10 // 3
# print( i)
#
# def test(goods_name,price,count,coupon,discount,freight):
#     discount_ = discount // 100 * 100
#     discount__ = discount_ / 100
#     if price >= 5000 and coupon <= price :
#         if discount < 100:
#             price = price - coupon
#         else:
#             price = price - coupon - discount__
#     print(price)
#
# def calc_order(*goods, coupon=0, point=0, freight=0):
#     """
#     计算订单最终应付金额
#     :param goods: 可变位置参数，每一项格式：(商品名,单品单价,采购数量)
#     :param coupon: 优惠券抵扣金额
#     :param point: 用户持有的总积分
#     :param freight: 运费金额
#     :return: 订单最终需要支付的总金额
#     """
#     # 步骤1：统计全部商品的货款总和
#     goods_total = 0.0
#     for name, unit_price, buy_cnt in goods:
#         goods_total += unit_price * buy_cnt
#
#     # 步骤2：优惠券抵扣逻辑（门槛：货款≥5000才可使用）
#     usable_coupon = 0
#     if goods_total >= 5000:
#         # 优惠券抵扣上限不能超过商品货款
#         usable_coupon = min(coupon, goods_total)
#
#     # 步骤3：积分抵扣逻辑（门槛：货款≥5000；仅整百积分抵扣，100积分=1元）
#     usable_point_yuan = 0
#     if goods_total >= 5000:
#         usable_point = point // 100 * 100  # 筛出可使用的整百积分
#         usable_point_yuan = usable_point / 100
#         # 积分抵扣上限：扣完优惠券后剩余的商品货款
#         usable_point_yuan = min(usable_point_yuan, goods_total - usable_coupon)
#
#     # 步骤4：核算商品实付货款 + 叠加运费得到订单总价
#     goods_pay = goods_total - usable_coupon - usable_point_yuan
#     final_total = goods_pay + freight
#     return round(final_total, 2)
#
#
# # 测试用例1：单笔商品达标门槛
# # 商品：手机单价6000、买1件；优惠券面额200；积分560（可抵扣5元）；运费12
# res1 = calc_order(("手机", 6000, 1), coupon=200, point=560, freight=12)
# print(f"订单1应付：{res1}元")
# # 演算：货款6000 -券200 -积分5 +运费12 = 5807
#
# # 测试用例2：货款不足5000，优惠券、积分全部失效
# res2 = calc_order(("耳机", 300, 2), coupon=50, point=1000, freight=8)
# print(f"订单2应付：{res2}元")
# # 演算：货款600无优惠 +运费8 = 608
#
# # 测试用例3：多件商品叠加凑门槛
# # 两件商品：冰箱3000*1、电视2500*1，合计货款5500；券300；积分1280（抵扣12元）；运费20
# res3 = calc_order(("冰箱", 3000, 1), ("电视", 2500, 1), coupon=300, point=1280, freight=20)
# print(f"订单3应付：{res3}元")