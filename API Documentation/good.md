# 获取单件饰品详情

## OpenAPI Specification

```yaml
openapi: 3.0.1
info:
  title: ''
  description: ''
  version: 1.0.0
paths:
  /api/v1/info/good:
    get:
      summary: 获取单件饰品详情
      deprecated: false
      description: >-
        🥇 获取单件饰品的详细数据接口，需用饰品good_id进行请求，good_id获取接口为
        [获取饰品的ID信息](http://docs.csqaq.com/api-187131777)
      operationId: __good_____api_v1_info_good_get
      tags:
        - 接口详情/饰品详情
        - api
      parameters:
        - name: id
          in: query
          description: 本站记录的饰品id
          required: true
          example: 7310
          schema:
            title: Id
            type: integer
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
                      goods_info:
                        type: object
                        properties:
                          id:
                            type: integer
                            title: 饰品good_id
                          turnover_number:
                            type: integer
                            title: steam成交量
                          turnover_avg_price:
                            type: integer
                            title: steam成交均价
                            description: 单位$
                          period_at:
                            type: string
                            title: steam成交量所属时间段
                          buff_id:
                            type: integer
                            title: buff平台饰品id
                          yyyp_id:
                            type: integer
                            title: yyyp平台饰品id
                          name:
                            type: string
                            title: 饰品中文名称
                          market_hash_name:
                            type: string
                            title: steam市场唯一英文名称
                          buff_sell_price:
                            type: number
                            title: buff在售价
                          buff_buy_price:
                            type: integer
                            title: buff求购价
                          buff_sell_num:
                            type: integer
                            title: buff在售数量
                          buff_buy_num:
                            type: integer
                            title: buff求购数量
                          yyyp_sell_price:
                            type: integer
                            title: yyyp在售价
                          yyyp_lease_num:
                            type: integer
                            title: yyyp在租数量
                          yyyp_transfer_price:
                            type: integer
                            title: yyyp过户底价
                          yyyp_lease_price:
                            type: number
                            title: yyyp短租价格
                          yyyp_long_lease_price:
                            type: integer
                            title: yyyp长租价格
                          yyyp_lease_annual:
                            type: number
                            title: yyyp短租年收益率
                          yyyp_long_lease_annual:
                            type: number
                            title: yyyp长租年收益率
                          yyyp_sell_num:
                            type: integer
                            title: yyyp在售数量
                          yyyp_steam_price:
                            type: number
                            title: yyyp的steam指导价
                          yyyp_buy_num:
                            type: integer
                            title: yyyp求购数量
                          yyyp_buy_price:
                            type: integer
                            title: yyyp求购价
                          sell_price_rate_1:
                            type: number
                            title: 近1日涨跌幅
                            description: 单位%
                          sell_price_rate_7:
                            type: number
                            title: 近7日涨跌幅
                            description: 单位%
                          sell_price_rate_30:
                            type: number
                            title: 近30日涨跌幅
                            description: 单位%
                          sell_price_rate_180:
                            type: number
                            title: 近180日涨跌幅
                            description: 单位%
                          sell_price_1:
                            type: number
                            title: 近1日涨跌量
                          sell_price_7:
                            type: number
                            title: 近7日涨跌量
                          sell_price_30:
                            type: number
                            title: 近30日涨跌量
                          sell_price_180:
                            type: number
                            title: 近180日涨跌量
                          steam_sell_price:
                            type: number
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
                          steam_buff_buy_conversion:
                            type: number
                            title: Steam求购挂刀比例
                          steam_buff_sell_conversion:
                            type: number
                            title: Steam在售挂刀比例
                          buff_steam_buy_conversion:
                            type: number
                            title: BUFF求购套现比例
                          buff_steam_sell_conversion:
                            type: number
                            title: BUFF售价套现比例
                          type_localized_name:
                            type: string
                            title: 饰品大类
                            description: 手套、匕首、音乐盒等
                          statistic:
                            type: integer
                            title: 存世量
                          img:
                            type: string
                            title: 饰品图片
                          updated_at:
                            type: string
                            title: 数据更新时间
                          rarity_localized_name:
                            type: string
                            title: 饰品品质
                            description: 普通级、受限、非凡、隐秘等
                          quality_localized_name:
                            type: string
                            title: 饰品类别
                            description: ★、普通、★ StatTrak™、纪念品等
                          exterior_localized_name:
                            type: string
                            title: 饰品磨损
                            description: 崭新出厂、略有磨损等
                          group_hash_name:
                            type: string
                            title: 所属类型名称
                          rank_num:
                            type: string
                            title: 热度排名
                          rank_num_change:
                            type: string
                            title: 热度排名变化（较上个周期）
                          def_index:
                            type: integer
                            title: 类型编号
                          paint_index:
                            type: integer
                            title: 皮肤编号
                          c5_sell_price:
                            type: number
                            title: c5game在售价
                          c5_sell_num:
                            type: integer
                            title: c5game在售数量
                          c5_lease_price:
                            type: number
                            title: c5game短租价格
                          c5_long_lease_price:
                            type: number
                            title: c5game长租价格
                          min_float:
                            type: string
                            title: 最小磨损值
                            nullable: true
                          max_float:
                            type: string
                            title: 最大磨损值
                            nullable: true
                        required:
                          - id
                          - turnover_number
                          - turnover_avg_price
                          - period_at
                          - buff_id
                          - yyyp_id
                          - name
                          - market_hash_name
                          - buff_sell_price
                          - buff_buy_price
                          - buff_sell_num
                          - buff_buy_num
                          - yyyp_sell_price
                          - yyyp_lease_num
                          - yyyp_transfer_price
                          - yyyp_lease_price
                          - yyyp_long_lease_price
                          - yyyp_lease_annual
                          - yyyp_long_lease_annual
                          - yyyp_sell_num
                          - yyyp_steam_price
                          - yyyp_buy_num
                          - yyyp_buy_price
                          - sell_price_rate_1
                          - sell_price_rate_7
                          - sell_price_rate_30
                          - sell_price_rate_180
                          - sell_price_1
                          - sell_price_7
                          - sell_price_30
                          - sell_price_180
                          - steam_sell_price
                          - steam_sell_num
                          - steam_buy_price
                          - steam_buy_num
                          - steam_buff_buy_conversion
                          - steam_buff_sell_conversion
                          - buff_steam_buy_conversion
                          - buff_steam_sell_conversion
                          - type_localized_name
                          - statistic
                          - img
                          - updated_at
                          - rarity_localized_name
                          - quality_localized_name
                          - exterior_localized_name
                          - group_hash_name
                          - rank_num
                          - rank_num_change
                          - def_index
                          - paint_index
                          - c5_sell_price
                          - c5_sell_num
                          - c5_lease_price
                          - c5_long_lease_price
                          - min_float
                          - max_float
                        x-apifox-orders:
                          - id
                          - turnover_number
                          - turnover_avg_price
                          - period_at
                          - buff_id
                          - yyyp_id
                          - name
                          - market_hash_name
                          - buff_sell_price
                          - buff_buy_price
                          - buff_sell_num
                          - buff_buy_num
                          - yyyp_sell_price
                          - yyyp_lease_num
                          - yyyp_transfer_price
                          - yyyp_lease_price
                          - yyyp_long_lease_price
                          - yyyp_lease_annual
                          - yyyp_long_lease_annual
                          - yyyp_sell_num
                          - yyyp_steam_price
                          - yyyp_buy_num
                          - yyyp_buy_price
                          - sell_price_rate_1
                          - sell_price_rate_7
                          - sell_price_rate_30
                          - sell_price_rate_180
                          - sell_price_1
                          - sell_price_7
                          - sell_price_30
                          - sell_price_180
                          - steam_sell_price
                          - steam_sell_num
                          - steam_buy_price
                          - steam_buy_num
                          - steam_buff_buy_conversion
                          - steam_buff_sell_conversion
                          - buff_steam_buy_conversion
                          - buff_steam_sell_conversion
                          - type_localized_name
                          - statistic
                          - img
                          - updated_at
                          - rarity_localized_name
                          - quality_localized_name
                          - exterior_localized_name
                          - group_hash_name
                          - rank_num
                          - rank_num_change
                          - def_index
                          - paint_index
                          - c5_sell_price
                          - c5_sell_num
                          - c5_lease_price
                          - c5_long_lease_price
                          - min_float
                          - max_float
                        title: 饰品信息
                        x-apifox-ignore-properties: []
                      button_list:
                        type: array
                        items:
                          type: object
                          properties:
                            id:
                              type: integer
                              title: 饰品good_id
                            name:
                              type: string
                              title: 磨损名称
                            current:
                              type: boolean
                              title: 是否为当前饰品
                            switch:
                              type: boolean
                              title: 是否为切换类别的按钮
                          required:
                            - id
                            - name
                            - current
                            - switch
                          x-apifox-orders:
                            - id
                            - name
                            - current
                            - switch
                          x-apifox-ignore-properties: []
                        title: 按钮列表
                        description: 同类饰品不同磨损类型的切换列表
                      dpl:
                        type: array
                        items:
                          type: object
                          properties:
                            key:
                              type: integer
                              title: 多普勒id
                            label:
                              type: string
                              title: 中文名称
                            value:
                              type: string
                              title: 英文数值
                            def_index:
                              type: string
                              title: 类型编号
                            paint_index:
                              type: string
                              title: 皮肤编号
                            short_name_en:
                              type: string
                              title: hash名称
                            buff_sell_price:
                              type: string
                              title: buff在售价
                            buff_buy_price:
                              type: string
                              title: buff求购价
                          required:
                            - key
                            - label
                            - value
                            - def_index
                            - paint_index
                            - short_name_en
                            - buff_sell_price
                            - buff_buy_price
                          x-apifox-orders:
                            - key
                            - label
                            - value
                            - def_index
                            - paint_index
                            - short_name_en
                            - buff_sell_price
                            - buff_buy_price
                          x-apifox-ignore-properties: []
                        title: 多普勒列表
                      is_collection:
                        type: array
                        items:
                          type: string
                        title: 废弃
                      statistic_list:
                        type: array
                        items:
                          type: object
                          properties:
                            name:
                              type: string
                              title: 饰品类型名称
                            statistic_at:
                              type: string
                              title: 最近统计日期
                            statistic:
                              type: integer
                              title: 存世量
                          required:
                            - name
                            - statistic_at
                            - statistic
                          x-apifox-orders:
                            - name
                            - statistic_at
                            - statistic
                          x-apifox-ignore-properties: []
                        title: 存世量列表
                        description: 存储同类型的不同饰品的存世量
                      container:
                        type: array
                        items:
                          type: object
                          properties:
                            id:
                              type: integer
                              title: 收藏品id
                            url:
                              type: string
                              title: 收藏品图片
                            name:
                              type: string
                              title: 收藏品名称
                            price:
                              type: number
                              title: 该武器箱当前价格
                            comment:
                              type: string
                              title: 备注
                              description: 包含大行动、稀有度、直售等信息
                            created_at:
                              type: string
                              title: 上线时间
                              description: 指游戏内的更新上线时间
                          required:
                            - id
                            - url
                            - name
                            - price
                            - comment
                            - created_at
                          x-apifox-orders:
                            - id
                            - url
                            - name
                            - price
                            - comment
                            - created_at
                          x-apifox-ignore-properties: []
                        title: 该饰品所属武器箱/收藏品
                    required:
                      - goods_info
                      - button_list
                      - dpl
                      - is_collection
                      - statistic_list
                      - container
                    x-apifox-orders:
                      - goods_info
                      - button_list
                      - dpl
                      - is_collection
                      - statistic_list
                      - container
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
                data:
                  goods_info:
                    id: 7310
                    turnover_number: 0
                    turnover_avg_price: 0
                    period_at: '2025-08-17T00:00:00'
                    buff_id: 43091
                    yyyp_id: 754
                    name: M9 刺刀（★） | 多普勒 (崭新出厂)
                    market_hash_name: ★ M9 Bayonet | Doppler (Factory New)
                    buff_sell_price: 13650.5
                    buff_buy_price: 13250
                    buff_sell_num: 998
                    buff_buy_num: 67
                    yyyp_sell_price: 13465
                    yyyp_lease_num: 194
                    yyyp_transfer_price: 14950
                    yyyp_lease_price: 2.51
                    yyyp_long_lease_price: 2.35
                    yyyp_lease_annual: 3.58
                    yyyp_long_lease_annual: 4.61
                    yyyp_sell_num: 1412
                    yyyp_steam_price: 12124.65
                    yyyp_buy_num: 149
                    yyyp_buy_price: 104830
                    sell_price_rate_1: -0.02
                    sell_price_rate_7: 2.65
                    sell_price_rate_15: 2.25
                    sell_price_rate_30: 3.41
                    sell_price_rate_90: -2.4
                    sell_price_rate_180: 26.45
                    sell_price_rate_365: 56.95
                    sell_price_1: -2.5
                    sell_price_7: 353
                    sell_price_15: 300.5
                    sell_price_30: 450.5
                    sell_price_90: -336
                    sell_price_180: 2855.5
                    sell_price_365: 4953
                    yyyp_sell_price_1: -73.5
                    yyyp_sell_price_7: 299
                    yyyp_sell_price_15: 197
                    yyyp_sell_price_30: 625
                    yyyp_sell_price_90: -815
                    yyyp_sell_price_180: 2797
                    yyyp_sell_price_365: 4850
                    yyyp_sell_price_rate_1: -0.54
                    yyyp_sell_price_rate_7: 2.27
                    yyyp_sell_price_rate_15: 1.49
                    yyyp_sell_price_rate_30: 4.87
                    yyyp_sell_price_rate_90: -5.71
                    yyyp_sell_price_rate_180: 26.22
                    yyyp_sell_price_rate_365: 56.3
                    r8_sell_price: 13998.99
                    r8_sell_num: 4
                    steam_sell_price: 0
                    steam_sell_num: 0
                    steam_buy_price: 15081.62
                    steam_buy_num: 8757
                    steam_buff_buy_conversion: 0.87
                    steam_buff_sell_conversion: 0.91
                    buff_steam_buy_conversion: 1.03
                    buff_steam_sell_conversion: 1.04
                    type_localized_name: 匕首
                    statistic: 29346
                    img: >-
                      https://g.fp.ps.netease.com/market/file/5aa9492eaa49f1631dbfe031hhfyOprC
                    updated_at: '2025-08-20T10:53:31'
                    rank_num: 208
                    rank_num_change: -59
                    def_index: 508
                    paint_index: 0
                    c5_sell_price: 0
                    c5_sell_num: 0
                    c5_lease_price: 0
                    c5_long_lease_price: 0
                    min_float: 0
                    max_float: 0.07
                    rarity_localized_name: 隐秘
                    quality_localized_name: ★
                    exterior_localized_name: 崭新出厂
                    group_hash_name: M9 Bayonet | Doppler
                  button_list:
                    - id: 7310
                      name: 崭新出厂
                      current: true
                      switch: false
                    - id: 7311
                      name: 略有磨损
                      current: false
                      switch: false
                    - id: 7895
                      name: ★ StatTrak™
                      current: false
                      switch: true
                  dpl:
                    - key: 146
                      label: Phase1
                      value: Phase1
                      def_index: 508
                      paint_index: 418
                      short_name_en: M9 Bayonet | Doppler (Phase 1)
                      buff_sell_price: 14050
                      buff_buy_price: 13700
                    - key: 147
                      label: Phase2
                      value: Phase2
                      def_index: 508
                      paint_index: 419
                      short_name_en: M9 Bayonet | Doppler (Phase 2)
                      buff_sell_price: 22850
                      buff_buy_price: 22250
                    - key: 148
                      label: Phase3
                      value: Phase3
                      def_index: 508
                      paint_index: 420
                      short_name_en: M9 Bayonet | Doppler (Phase 3)
                      buff_sell_price: 13651
                      buff_buy_price: 13250
                    - key: 149
                      label: Phase4
                      value: Phase4
                      def_index: 508
                      paint_index: 421
                      short_name_en: M9 Bayonet | Doppler (Phase 4)
                      buff_sell_price: 15948
                      buff_buy_price: 15500
                    - key: 150
                      label: 黑珍珠
                      value: Black Pearl
                      def_index: 508
                      paint_index: 417
                      short_name_en: M9 Bayonet | Doppler (Black Pearl)
                      buff_sell_price: 100000
                      buff_buy_price: 45990
                    - key: 151
                      label: 红宝石
                      value: Ruby
                      def_index: 508
                      paint_index: 415
                      short_name_en: M9 Bayonet | Doppler (Ruby)
                      buff_sell_price: 104300
                      buff_buy_price: 99010
                    - key: 152
                      label: 蓝宝石
                      value: Sapphire
                      def_index: 508
                      paint_index: 416
                      short_name_en: M9 Bayonet | Doppler (Sapphire)
                      buff_sell_price: 73500
                      buff_buy_price: 68920
                  is_collection: []
                  statistic_list:
                    - name: Phase1
                      statistic_at: '2025-06-09T15:00:00'
                      statistic: 6762
                    - name: Phase2
                      statistic_at: '2025-06-09T15:00:00'
                      statistic: 6966
                    - name: Phase3
                      statistic_at: '2025-06-09T15:00:00'
                      statistic: 6694
                    - name: Phase4
                      statistic_at: '2025-06-09T15:00:00'
                      statistic: 7168
                    - name: 黑珍珠
                      statistic_at: '2025-06-09T15:00:00'
                      statistic: 190
                    - name: 红宝石
                      statistic_at: '2025-06-09T15:00:00'
                      statistic: 760
                    - name: 蓝宝石
                      statistic_at: '2025-06-09T15:00:00'
                      statistic: 806
                  container:
                    - id: 3
                      url: >-
                        https://g.fp.ps.netease.com/market/file/5a9fd45169b21ae4e2268192XHxJ5hrs
                      name: 幻彩 3 号武器箱
                      price: 24.59
                      comment: 稀有掉落
                      created_at: '2016-04-27T00:00:00'
                      roi: 42.49
                    - id: 16
                      url: >-
                        https://g.fp.ps.netease.com/market/file/5a9fd45302c9a18f3c9eca349z1RAAZ9
                      name: 幻彩 2 号武器箱
                      price: 26.49
                      comment: 稀有掉落
                      created_at: '2015-04-15T00:00:00'
                      roi: 47.18
                    - id: 14
                      url: >-
                        https://g.fp.ps.netease.com/market/file/5a9fd44f6f0494db8b736a20wr58RkEJ
                      name: 幻彩武器箱
                      price: 33.97
                      comment: 稀有掉落
                      created_at: '2015-01-08T00:00:00'
                      roi: 54.66
                msg: Success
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
      x-apifox-folder: 接口详情/饰品详情
      x-apifox-status: released
      x-run-in-apifox: https://app.apifox.com/web/project/4711104/apis/api-187131780-run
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
