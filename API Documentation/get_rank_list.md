# 获取排行榜单信息接口

## OpenAPI Specification

```yaml
openapi: 3.0.1
info:
  title: ''
  description: ''
  version: 1.0.0
paths:
  /api/v1/info/get_rank_list:
    post:
      summary: 获取排行榜单信息接口
      deprecated: false
      description: |-
        🥇 获取全站所有饰品的各个指标（价格、租赁、挂刀套现、成交量、存世量、饰品总市值、在售数量、求购数量、在租数量）的排行榜数据

        对应网站页面 [CSQAQ-排行榜单](https://csqaq.com/rank) 
      operationId: __rank_____api_v1_info_get_rank_list_post
      tags:
        - 接口详情/ 涨跌/热门排行/获取排行榜信息
        - api
      parameters:
        - name: ApiToken
          in: header
          description: 用户请求令牌（请自行申请）
          required: true
          example: '{{APITOKEN}}'
          schema:
            type: string
            default: '{{APITOKEN}}'
      requestBody:
        content:
          application/json:
            schema:
              type: object
              properties:
                page_index:
                  title: 查询页码
                  minimum: 1
                  type: integer
                page_size:
                  title: 每页的记录数
                  maximum: 500
                  minimum: 1
                  type: integer
                search:
                  title: 模糊搜索
                  type: string
                filter:
                  title: 饰品筛选
                  type: object
                  x-apifox-orders: []
                  properties: {}
                  description: >-
                    ------------------

                    :::tip

                    因Body参数过多，本页展示内容有限，请跳转（
                    [排行榜接口Body参数](http://docs.csqaq.com/doc-4619235) 文档中查看 ）

                    :::
                  x-apifox-ignore-properties: []
                show_recently_price:
                  type: boolean
                  title: 是否返回最近30天价格
              x-apifox-refs: {}
              x-apifox-orders:
                - page_index
                - page_size
                - search
                - filter
                - show_recently_price
              required:
                - page_index
                - page_size
                - filter
              x-apifox-ignore-properties: []
            example:
              page_index: 1
              page_size: 15
              show_recently_price: false
              filter:
                排序:
                  - 价格_售价减求购价(百分比)_升序(BUFF)
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                type: object
                properties:
                  code:
                    type: integer
                    title: 响应码
                  msg:
                    type: string
                    title: 字段排序依据
                  data:
                    type: object
                    properties:
                      current_page:
                        type: integer
                        title: 当前页码
                      data:
                        type: array
                        items:
                          type: object
                          properties:
                            id:
                              type: integer
                              title: 饰品id
                            name:
                              type: string
                              title: 饰品名称
                            exterior_localized_name:
                              type: string
                              title: 磨损
                              nullable: true
                            rarity_localized_name:
                              type: string
                              title: 品质
                            img:
                              type: string
                              title: 饰品图片
                            buff_sell_price:
                              type: integer
                              title: buff在售价
                            buff_sell_num:
                              type: integer
                              title: buff在售数量
                            buff_buy_price:
                              type: integer
                              title: buff求购价
                            buff_buy_num:
                              type: integer
                              title: buff求购数量
                            buff_price_chg:
                              type: number
                              title: 近24小时变动率
                            steam_sell_price:
                              type: integer
                              title: steam在售价
                            steam_sell_num:
                              type: integer
                              title: steam在售数量
                            steam_buy_price:
                              type: number
                              title: steam求购价
                            steam_buy_num:
                              type: integer
                              title: steam求购数量
                            yyyp_sell_price:
                              type: integer
                              title: yyyp在售价
                            yyyp_sell_num:
                              type: integer
                              title: yyyp在售数量
                            yyyp_buy_price:
                              type: integer
                              title: yyyp求购价
                            yyyp_buy_num:
                              type: integer
                              title: yyyp求购数量
                            yyyp_lease_price:
                              type: number
                              title: yyyp短租价格
                            yyyp_long_lease_price:
                              type: number
                              title: yyyp长租价格
                            sell_price_1:
                              type: number
                              title: 近1天价格变动
                            sell_price_7:
                              type: number
                              title: 近7天价格变动
                            sell_price_15:
                              type: integer
                              title: 近15天价格变动
                            sell_price_30:
                              type: integer
                              title: 近30天价格变动
                            sell_price_90:
                              type: integer
                              title: 近90天价格变动
                            sell_price_180:
                              type: number
                              title: 近180天价格变动
                            sell_price_365:
                              type: integer
                              title: 近365天价格变动
                            sell_price_rate_1:
                              type: number
                              title: 近1天价格变动率
                            sell_price_rate_7:
                              type: number
                              title: 近7天价格变动率
                            sell_price_rate_15:
                              type: number
                              title: 近15天价格变动率
                            sell_price_rate_30:
                              type: number
                              title: 近30天价格变动率
                            sell_price_rate_90:
                              type: number
                              title: 近90天价格变动率
                            sell_price_rate_180:
                              type: number
                              title: 近180天价格变动率
                            sell_price_rate_365:
                              type: number
                              title: 近365天价格变动率
                            created_at:
                              type: string
                              title: 排行榜更新时间
                            rank_num:
                              type: integer
                              title: 饰品热度排名
                          required:
                            - id
                            - name
                            - exterior_localized_name
                            - rarity_localized_name
                            - img
                            - buff_sell_price
                            - buff_sell_num
                            - buff_buy_price
                            - buff_buy_num
                            - buff_price_chg
                            - steam_sell_price
                            - steam_sell_num
                            - steam_buy_price
                            - steam_buy_num
                            - yyyp_sell_price
                            - yyyp_sell_num
                            - yyyp_buy_price
                            - yyyp_buy_num
                            - yyyp_lease_price
                            - yyyp_long_lease_price
                            - sell_price_1
                            - sell_price_7
                            - sell_price_15
                            - sell_price_30
                            - sell_price_90
                            - sell_price_180
                            - sell_price_365
                            - sell_price_rate_1
                            - sell_price_rate_7
                            - sell_price_rate_15
                            - sell_price_rate_30
                            - sell_price_rate_90
                            - sell_price_rate_180
                            - sell_price_rate_365
                            - created_at
                            - rank_num
                          x-apifox-orders:
                            - id
                            - name
                            - exterior_localized_name
                            - rarity_localized_name
                            - img
                            - buff_sell_price
                            - buff_sell_num
                            - buff_buy_price
                            - buff_buy_num
                            - buff_price_chg
                            - steam_sell_price
                            - steam_sell_num
                            - steam_buy_price
                            - steam_buy_num
                            - yyyp_sell_price
                            - yyyp_sell_num
                            - yyyp_buy_price
                            - yyyp_buy_num
                            - yyyp_lease_price
                            - yyyp_long_lease_price
                            - sell_price_1
                            - sell_price_7
                            - sell_price_15
                            - sell_price_30
                            - sell_price_90
                            - sell_price_180
                            - sell_price_365
                            - sell_price_rate_1
                            - sell_price_rate_7
                            - sell_price_rate_15
                            - sell_price_rate_30
                            - sell_price_rate_90
                            - sell_price_rate_180
                            - sell_price_rate_365
                            - created_at
                            - rank_num
                          x-apifox-ignore-properties: []
                      recently_data:
                        type: object
                        properties: {}
                        x-apifox-orders: []
                        title: 近30天图表走势
                        x-apifox-ignore-properties: []
                    required:
                      - current_page
                      - data
                      - recently_data
                    x-apifox-orders:
                      - current_page
                      - data
                      - recently_data
                    title: 响应数据
                    x-apifox-ignore-properties: []
                required:
                  - code
                  - msg
                  - data
                x-apifox-orders:
                  - code
                  - msg
                  - data
                x-apifox-ignore-properties: []
              example:
                code: 200
                msg: sell_buy_diff_chg_buff
                data:
                  current_page: 1
                  data:
                    - id: 15115
                      name: 印花 | gxx- | 2022年安特卫普锦标赛
                      buff_price_chg: 0
                      exterior_localized_name: null
                      rarity_localized_name: 高级
                      img: >-
                        https://g.fp.ps.netease.com/market/file/6271d3e60c02f73e83107620PL9IgGVU04
                      buff_sell_price: 0.02
                      steam_sell_price: 0.04
                      steam_buy_price: 0.03
                      buff_buy_price: 0.06
                      yyyp_lease_price: 0
                      yyyp_long_lease_price: 0
                      yyyp_sell_price: 0.02
                      yyyp_buy_price: 0
                      buff_buy_num: 11
                      yyyp_sell_num: 545
                      yyyp_buy_num: 0
                      steam_sell_num: 4886
                      steam_buy_num: 401
                      buff_sell_num: 323
                      sell_price_1: 0
                      sell_price_7: 0
                      sell_price_15: 0
                      sell_price_30: 0
                      sell_price_90: 0
                      sell_price_180: -0.01
                      sell_price_365: -0.02
                      created_at: '2025-08-07T14:20:19'
                      sell_price_rate_1: 0
                      sell_price_rate_7: 0
                      sell_price_rate_15: 0
                      sell_price_rate_30: 0
                      sell_price_rate_90: 0
                      sell_price_rate_180: -33.33
                      sell_price_rate_365: -50
                      rank_num: 0
                      sell_buy_diff_chg_buff: -66.67
                  recently_data: {}
          headers: {}
          x-apifox-name: 成功
        '422':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/HTTPValidationError'
          headers: {}
          x-apifox-name: Validation Error
      security: []
      x-apifox-folder: 接口详情/ 涨跌/热门排行/获取排行榜信息
      x-apifox-status: released
      x-run-in-apifox: https://app.apifox.com/web/project/4711104/apis/api-187131776-run
components:
  schemas:
    HTTPValidationError:
      title: HTTPValidationError
      type: object
      properties:
        detail:
          title: Detail
          type: array
          items:
            $ref: '#/components/schemas/ValidationError'
      x-apifox-orders:
        - detail
      x-apifox-ignore-properties: []
      x-apifox-folder: ''
    ValidationError:
      title: ValidationError
      required:
        - loc
        - msg
        - type
      type: object
      properties:
        loc:
          title: Location
          type: array
          items:
            type: string
        msg:
          title: Message
          type: string
        type:
          title: Error Type
          type: string
      x-apifox-orders:
        - loc
        - msg
        - type
      x-apifox-ignore-properties: []
      x-apifox-folder: ''
  securitySchemes: {}
servers:
  - url: https://api.csqaq.com
    description: 正式环境
security: []

```
