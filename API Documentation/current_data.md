# 获取首页相关数据

## OpenAPI Specification

```yaml
openapi: 3.0.1
info:
  title: ''
  description: ''
  version: 1.0.0
paths:
  /api/v1/current_data:
    get:
      summary: 获取首页相关数据
      deprecated: false
      description: >
        🥇 获取本站 [CSQAQ-首页](https://csqaq.com/home)
        记录的饰品指数信息，包括指数数据、涨跌分布、在线人数数据、今日指数走势等

        <TipGood>提示：该接口不需要ApiToken的验证</TipGood>
      operationId: ______________api_v1_current_data_get
      tags:
        - 接口详情/饰品指数
        - api
      parameters:
        - name: type
          in: query
          description: 饰品指数数据类型
          required: true
          example: init
          schema:
            type: string
            title: Type
            enum:
              - init
              - hours
              - kline
              - lease
            x-apifox-enum:
              - name: ''
                value: init
                description: 日线数据
              - name: ''
                value: hours
                description: 时线数据
              - name: ''
                value: kline
                description: k线数据
              - name: ''
                value: lease
                description: 租赁数据
        - name: ApiToken
          in: header
          description: 用户请求令牌（请自行申请）
          required: true
          example: '{{APITOKEN}}'
          schema:
            type: string
            default: '{{APITOKEN}}'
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
                    title: 响应状态码
                  msg:
                    type: string
                    title: 响应信息
                  data:
                    type: object
                    properties:
                      sub_index_data:
                        type: array
                        items:
                          type: object
                          properties:
                            id:
                              type: integer
                              title: 指数id
                            name:
                              type: string
                              title: 指数名称
                            name_key:
                              type: string
                              title: 指数key
                            img:
                              type: string
                              title: 指数图片url
                            market_index:
                              type: number
                              title: 当前饰品指数
                            chg_num:
                              type: number
                              title: 指数今日变动
                            chg_rate:
                              type: number
                              title: 指数今日变动率
                            open:
                              type: number
                              title: 今日指数开盘值
                            close:
                              type: number
                              title: 今日指数收盘值
                            high:
                              type: number
                              title: 今日指数最高值
                            low:
                              type: number
                              title: 今日指数最低值
                            updated_at:
                              type: string
                              title: 更新时间
                          required:
                            - id
                            - name
                            - name_key
                            - img
                            - market_index
                            - chg_num
                            - chg_rate
                            - open
                            - close
                            - low
                            - updated_at
                          x-apifox-orders:
                            - id
                            - name
                            - name_key
                            - img
                            - market_index
                            - chg_num
                            - chg_rate
                            - open
                            - close
                            - high
                            - low
                            - updated_at
                          x-apifox-ignore-properties: []
                        title: 饰品指数数据
                      chg_type_data:
                        type: array
                        items:
                          type: object
                          properties:
                            total_price:
                              type: number
                              title: 饰品总市值
                            name:
                              type: string
                              title: 类型名称
                            price_diff_1:
                              type: number
                              title: 近1日涨跌幅
                            price_diff_7:
                              type: number
                              title: ' 近7日涨跌幅'
                            price_diff_15:
                              type: number
                              title: 近15日涨跌幅
                            price_diff_30:
                              type: number
                              title: 近30日涨跌幅
                            price_diff_90:
                              type: number
                              title: 近90日涨跌幅
                            price_diff_180:
                              type: number
                              title: 近180日涨跌幅
                            icon_url:
                              type: string
                              title: 饰品icon地址
                            type:
                              type: string
                              title: 所属大类
                              description: >-
                                ['印花', '其他', '步枪', '微型冲锋枪', '匕首', '探员', '手套',
                                '手枪']
                          required:
                            - total_price
                            - name
                            - price_diff_1
                            - price_diff_7
                            - price_diff_15
                            - price_diff_30
                            - price_diff_90
                            - price_diff_180
                            - icon_url
                            - type
                          x-apifox-orders:
                            - total_price
                            - name
                            - price_diff_1
                            - price_diff_7
                            - price_diff_15
                            - price_diff_30
                            - price_diff_90
                            - price_diff_180
                            - icon_url
                            - type
                          x-apifox-ignore-properties: []
                        title: 饰品类型-涨跌分布
                      chg_price_data:
                        type: array
                        items:
                          type: object
                          properties:
                            xKey:
                              type: string
                              title: 价格类型
                              description: '[''大件'', ''小件'', ''中小件'', ''中件'', ''中大件'']'
                            total_price:
                              type: number
                              title: 饰品总市值
                            price_diff_1:
                              type: number
                              title: 近1日涨跌幅
                            price_diff_7:
                              type: number
                              title: 近7日涨跌幅
                            price_diff_15:
                              type: number
                              title: 近15日涨跌幅
                            price_diff_30:
                              type: number
                              title: 近30日涨跌幅
                            price_diff_90:
                              type: number
                              title: 近90日涨跌幅
                            price_diff_180:
                              type: number
                              title: 近180日涨跌幅
                          required:
                            - xKey
                            - total_price
                            - price_diff_1
                            - price_diff_7
                            - price_diff_15
                            - price_diff_30
                            - price_diff_90
                            - price_diff_180
                          x-apifox-orders:
                            - xKey
                            - total_price
                            - price_diff_1
                            - price_diff_7
                            - price_diff_15
                            - price_diff_30
                            - price_diff_90
                            - price_diff_180
                          x-apifox-ignore-properties: []
                        title: 价格区间-涨跌分布
                      rate_data:
                        type: object
                        properties:
                          count_zero_1:
                            type: integer
                            title: 近1日持平数
                          count_negative_1:
                            type: integer
                            title: 近1日下跌数
                          count_positive_1:
                            type: integer
                            title: 近1日上涨数
                          count_zero_7:
                            type: integer
                            title: 近7日持平数
                          count_negative_7:
                            type: integer
                            title: 近1日下跌数
                          count_positive_7:
                            type: integer
                            title: 近7日上涨数
                          count_zero_15:
                            type: integer
                            title: 近15日持平数
                          count_negative_15:
                            type: integer
                            title: 近15日下跌数
                          count_positive_15:
                            type: integer
                            title: 近15日上涨数
                          count_zero_30:
                            type: integer
                            title: 近30日持平数
                          count_negative_30:
                            type: integer
                            title: 近30日下跌数
                          count_positive_30:
                            type: integer
                            title: 近30日上涨数
                          count_zero_90:
                            type: integer
                            title: 近90日持平数
                          count_negative_90:
                            type: integer
                            title: 近90日下跌数
                          count_positive_90:
                            type: integer
                            title: 近90日上涨数
                          count_zero_180:
                            type: integer
                            title: 近180日持平数
                          count_negative_180:
                            type: integer
                            title: 近180日下跌数
                          count_positive_180:
                            type: integer
                            title: 近180日上涨数
                        required:
                          - count_zero_1
                          - count_negative_1
                          - count_positive_1
                          - count_zero_7
                          - count_negative_7
                          - count_positive_7
                          - count_zero_15
                          - count_negative_15
                          - count_positive_15
                          - count_zero_30
                          - count_negative_30
                          - count_positive_30
                          - count_zero_90
                          - count_negative_90
                          - count_positive_90
                          - count_zero_180
                          - count_negative_180
                          - count_positive_180
                        x-apifox-orders:
                          - count_zero_1
                          - count_negative_1
                          - count_positive_1
                          - count_zero_7
                          - count_negative_7
                          - count_positive_7
                          - count_zero_15
                          - count_negative_15
                          - count_positive_15
                          - count_zero_30
                          - count_negative_30
                          - count_positive_30
                          - count_zero_90
                          - count_negative_90
                          - count_positive_90
                          - count_zero_180
                          - count_negative_180
                          - count_positive_180
                        title: 涨跌分布数量 时间段内上涨/下跌/持平的饰品数量
                        description: 时间段内上涨/下跌/持平的饰品数量
                        x-apifox-ignore-properties: []
                      online_number:
                        type: object
                        properties:
                          current_number:
                            type: integer
                            title: 当前在线人数
                          today_peak:
                            type: integer
                            title: 今日峰值人数
                          month_peak:
                            type: integer
                            title: 本月峰值人数
                          month_player:
                            type: integer
                            title: 全球月活玩家
                          same_month_player:
                            type: integer
                            title: 上月全球月活玩家
                          same_time_number:
                            type: integer
                            title: 昨日同时段在线人数
                          rate:
                            type: number
                            title: 今日人数涨跌幅
                          same_time_number_week:
                            type: integer
                            title: 上周同时段在线人数
                          rate_week:
                            type: number
                            title: 本周人数涨跌幅
                          created_at:
                            type: string
                            title: 数据更新时间
                        required:
                          - current_number
                          - today_peak
                          - month_peak
                          - month_player
                          - same_month_player
                          - same_time_number
                          - rate
                          - same_time_number_week
                          - rate_week
                          - created_at
                        x-apifox-orders:
                          - current_number
                          - today_peak
                          - month_peak
                          - month_player
                          - same_month_player
                          - same_time_number
                          - rate
                          - same_time_number_week
                          - rate_week
                          - created_at
                        title: 在线人数数据
                        x-apifox-ignore-properties: []
                      online_chart:
                        type: array
                        items:
                          type: object
                          properties:
                            m:
                              type: integer
                              title: 每日峰值人数
                            d:
                              type: string
                              title: 时间
                              description: 格式：yyyy-MM-dd HH:mm:ss
                          required:
                            - m
                            - d
                          x-apifox-orders:
                            - m
                            - d
                          x-apifox-ignore-properties: []
                        title: 在线人数图表数据
                        description: 近三个月每日峰值人数(不含今天)
                      greedy:
                        type: array
                        items:
                          type: array
                          items:
                            oneOf:
                              - type: string
                                description: 日期
                              - type: number
                                description: 情绪值
                        title: 市场情绪监测值
                      greedy_status:
                        type: object
                        properties:
                          level:
                            type: string
                            title: 情绪等级
                            enum:
                              - low
                              - medium
                              - high
                            x-apifox-enum:
                              - value: low
                                name: 低迷
                                description: ''
                              - value: medium
                                name: 中等
                                description: ''
                              - value: high
                                name: 活跃
                                description: ''
                          label:
                            type: string
                            title: 情绪等级中文
                        x-apifox-orders:
                          - level
                          - label
                        required:
                          - level
                          - label
                        x-apifox-ignore-properties: []
                      alteration:
                        type: array
                        items:
                          type: object
                          properties:
                            good_id:
                              type: integer
                              title: 饰品good_id
                            img:
                              type: string
                              title: 饰品图片
                            name:
                              type: string
                              title: 饰品名称
                            yyyp_sell_price:
                              type: number
                              title: 悠悠有品在售价
                            buff_id:
                              type: integer
                              title: buff饰品id
                            yyyp_id:
                              type: integer
                              title: 悠悠有品饰品id
                            monitor_key:
                              type: string
                              title: 异动关键指标
                              description: |-
                                buff_sell_price 在售底价
                                buff_sell_num 在售数量
                                buff_buy_num 求购数量
                                yyyp_sell_price 在售底价
                                yyyp_sell_num 在售数量
                                yyyp_buy_num 求购数量
                            origin:
                              type: integer
                              title: 变动前数据
                            target:
                              type: integer
                              title: 变动后数据
                            difference:
                              type: integer
                              title: 变动前后差值
                            origin_sell_price:
                              type: number
                              title: 变动前在售价格
                            origin_sell_num:
                              type: integer
                              title: 变动前在售数量
                            origin_buy_price:
                              type: number
                              title: 变动前求购价格
                            origin_buy_num:
                              type: integer
                              title: 变动前求购数量
                            target_sell_price:
                              type: number
                              title: 变动后在售价格
                            target_sell_num:
                              type: integer
                              title: 变动后在售数量
                            target_buy_price:
                              type: number
                              title: 变动后在求购数量
                            target_buy_num:
                              type: integer
                              title: 变动后求购数量
                            created_at:
                              type: string
                              title: 异动创建时间
                          required:
                            - good_id
                            - img
                            - name
                            - yyyp_sell_price
                            - buff_id
                            - yyyp_id
                            - monitor_key
                            - origin
                            - target
                            - difference
                            - origin_sell_price
                            - origin_sell_num
                            - origin_buy_price
                            - origin_buy_num
                            - target_sell_price
                            - target_sell_num
                            - target_buy_price
                            - target_buy_num
                            - created_at
                          x-apifox-orders:
                            - good_id
                            - img
                            - name
                            - yyyp_sell_price
                            - buff_id
                            - yyyp_id
                            - monitor_key
                            - origin
                            - target
                            - difference
                            - origin_sell_price
                            - origin_sell_num
                            - origin_buy_price
                            - origin_buy_num
                            - target_sell_price
                            - target_sell_num
                            - target_buy_price
                            - target_buy_num
                            - created_at
                          x-apifox-ignore-properties: []
                        title: 饰品异动数据
                      view_count:
                        type: array
                        items:
                          type: object
                          properties:
                            id:
                              type: integer
                              title: 饰品good_id
                            name:
                              type: string
                              title: 饰品名称
                            img:
                              type: string
                              title: 饰品图片
                            rank_num:
                              type: integer
                              title: 当前浏览量排行
                            rank_num_change:
                              type: integer
                              title: 浏览量排行上涨排名
                          required:
                            - id
                            - name
                            - img
                            - rank_num
                            - rank_num_change
                          x-apifox-orders:
                            - id
                            - name
                            - img
                            - rank_num
                            - rank_num_change
                          x-apifox-ignore-properties: []
                        title: 大家都在看
                      card_price:
                        type: array
                        items:
                          type: object
                          properties:
                            card_price:
                              type: integer
                              title: 美金卡价格
                            created_at:
                              type: string
                              title: 美金卡价格
                          required:
                            - card_price
                            - created_at
                          x-apifox-orders:
                            - card_price
                            - created_at
                          x-apifox-ignore-properties: []
                        title: 美金卡数据
                    required:
                      - sub_index_data
                      - chg_type_data
                      - chg_price_data
                      - rate_data
                      - online_number
                      - online_chart
                      - greedy
                      - greedy_status
                      - alteration
                      - view_count
                      - card_price
                    x-apifox-orders:
                      - sub_index_data
                      - chg_type_data
                      - chg_price_data
                      - rate_data
                      - online_number
                      - online_chart
                      - greedy
                      - greedy_status
                      - alteration
                      - view_count
                      - card_price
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
      x-apifox-folder: 接口详情/饰品指数
      x-apifox-status: released
      x-run-in-apifox: https://app.apifox.com/web/project/4711104/apis/api-187131779-run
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
