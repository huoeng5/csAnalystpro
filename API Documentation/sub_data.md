# 获取指数详情数据

## OpenAPI Specification

```yaml
openapi: 3.0.1
info:
  title: ''
  description: ''
  version: 1.0.0
paths:
  /api/v1/sub_data:
    get:
      summary: 获取指数详情数据
      deprecated: false
      description: >-
        🥇 获取本站 [CSQAQ-首页](https://csqaq.com/home) 记录的指数数据  -> 包括今天涨跌数据、图表的数据


        子指数id（从[获取首页相关数据](https://docs.csqaq.com/api-187131779)接口中的sub_index_data中获取）


        ![image.png](https://api.apifox.com/api/v1/projects/4711104/resources/475601/image-preview)
      tags:
        - 接口详情/饰品指数
      parameters:
        - name: id
          in: query
          description: 子指数id（从sub_index_data中获取）
          required: false
          example: '1'
          schema:
            type: string
        - name: type
          in: query
          description: 数据类型（日线、时线）
          required: false
          example: daily
          schema:
            type: string
            enum:
              - daily
              - hours
            x-apifox-enum:
              - value: daily
                name: 日线
                description: ''
              - value: hours
                name: 小时线
                description: ''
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
                  msg:
                    type: string
                  data:
                    type: object
                    properties:
                      timestamp:
                        type: array
                        items:
                          type: integer
                        title: 时间戳
                      count:
                        type: object
                        properties:
                          name:
                            type: string
                            title: 指数名称
                          img:
                            type: string
                            title: 指数图片
                          now:
                            type: number
                            title: 当前饰品指数
                          amplitude:
                            type: number
                            title: 指数今日变动
                          rate:
                            type: number
                            title: 指数今日变动率
                          max_value:
                            type: integer
                            title: 指数今日最高值
                          min_value:
                            type: number
                            title: 指数今日最低值
                          consecutive_days:
                            type: integer
                            title: 连涨/跌天数：正=涨，负=跌
                        required:
                          - name
                          - img
                          - now
                          - amplitude
                          - rate
                          - max_value
                          - min_value
                          - consecutive_days
                        x-apifox-orders:
                          - name
                          - img
                          - now
                          - amplitude
                          - rate
                          - max_value
                          - min_value
                          - consecutive_days
                        title: 指数数据
                      main_data:
                        type: array
                        items:
                          type: array
                          items:
                            type: number
                        title: 图表数据列表
                        description: |-
                          init、hours 选项
                          数据格式：[饰品指数值，涨跌幅，涨跌幅比率]

                          kline选项
                          数据格式：[忽略，开盘指数，收盘指数，最高，最低]
                      hourly_list:
                        type: array
                        items:
                          type: number
                        title: 今日指数走势
                        description: 记录时间0点-24点
                    required:
                      - timestamp
                      - count
                      - main_data
                      - hourly_list
                    x-apifox-orders:
                      - timestamp
                      - count
                      - main_data
                      - hourly_list
                required:
                  - code
                  - msg
                  - data
                x-apifox-orders:
                  - code
                  - msg
                  - data
          headers: {}
          x-apifox-name: 成功
      security: []
      x-apifox-folder: 接口详情/饰品指数
      x-apifox-status: released
      x-run-in-apifox: https://app.apifox.com/web/project/4711104/apis/api-230764015-run
components:
  schemas: {}
  securitySchemes: {}
servers:
  - url: https://api.csqaq.com
    description: 正式环境
security: []

```
