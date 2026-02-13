# 获取单个武器箱开箱回报率走势

## OpenAPI Specification

```yaml
openapi: 3.0.1
info:
  title: ''
  description: ''
  version: 1.0.0
paths:
  /api/v1/info/roi_detail:
    get:
      summary: 获取单个武器箱开箱回报率走势
      deprecated: false
      description: >
        🥇 获取获取单个武器箱开箱回报率走势（对应网站页面
        [CSQAQ-开箱数据-开箱回报率](https://csqaq.com/stat/case) ）点击的武器箱走势



        ![image.png](https://api.apifox.com/api/v1/projects/4711104/resources/549495/image-preview)
      operationId: __________api_v1_stat_case_get
      tags:
        - 接口详情/ 武器箱数据
        - api
      parameters:
        - name: id
          in: query
          description: 武器箱id，从【获取武器箱开箱回报率列表】获取
          required: false
          example: '1'
          schema:
            type: string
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
                    type: array
                    items:
                      type: object
                      properties:
                        income:
                          type: number
                          title: 预期收益
                          description: 单位CNY
                        roi:
                          type: number
                          title: 开箱回报率
                          description: 单位%
                        date:
                          type: string
                          title: 日期
                      required:
                        - income
                        - roi
                        - date
                      x-apifox-orders:
                        - income
                        - roi
                        - date
                    title: 响应数据
                required:
                  - code
                  - msg
                  - data
                x-apifox-orders:
                  - code
                  - msg
                  - data
              example:
                code: 200
                msg: Success
                data:
                  - income: 8.59
                    roi: 36.12
                    date: '2025-07-10T17:58:00'
                  - income: 8.62
                    roi: 36.23
                    date: '2025-07-10T18:58:00'
                  - income: 8.67
                    roi: 36.42
                    date: '2025-07-10T19:58:00'
                  - income: 8.73
                    roi: 36.66
                    date: '2025-07-10T20:58:00'
                  - income: 8.75
                    roi: 36.75
                    date: '2025-07-10T21:58:00'
                  - income: 8.74
                    roi: 36.73
                    date: '2025-07-10T22:58:00'
                  - income: 8.76
                    roi: 36.79
                    date: '2025-07-10T23:58:00'
                  - income: 8.76
                    roi: 36.77
                    date: '2025-07-11T00:58:00'
                  - income: 8.76
                    roi: 36.77
                    date: '2025-07-11T01:58:00'
                  - income: 8.77
                    roi: 36.83
                    date: '2025-07-11T02:58:00'
                  - income: 8.77
                    roi: 36.82
                    date: '2025-07-11T03:58:00'
                  - income: 8.77
                    roi: 36.85
                    date: '2025-07-11T04:58:00'
                  - income: 8.77
                    roi: 36.76
                    date: '2025-07-11T05:58:00'
                  - income: 8.77
                    roi: 36.76
                    date: '2025-07-11T06:58:00'
                  - income: 8.77
                    roi: 36.71
                    date: '2025-07-11T07:58:00'
                  - income: 8.76
                    roi: 36.75
                    date: '2025-07-11T08:58:00'
                  - income: 8.76
                    roi: 36.72
                    date: '2025-07-11T09:58:00'
                  - income: 8.74
                    roi: 36.64
                    date: '2025-07-11T10:58:00'
                  - income: 8.75
                    roi: 36.68
                    date: '2025-07-11T11:58:00'
                  - income: 8.75
                    roi: 36.75
                    date: '2025-07-11T12:58:00'
                  - income: 8.76
                    roi: 36.81
                    date: '2025-07-11T13:58:00'
                  - income: 8.75
                    roi: 36.79
                    date: '2025-07-11T14:58:00'
                  - income: 8.75
                    roi: 36.77
                    date: '2025-07-11T15:58:00'
                  - income: 8.74
                    roi: 36.76
                    date: '2025-07-11T16:58:00'
                  - income: 8.73
                    roi: 36.66
                    date: '2025-07-11T17:58:00'
                  - income: 8.74
                    roi: 36.74
                    date: '2025-07-11T18:58:00'
                  - income: 8.74
                    roi: 36.73
                    date: '2025-07-11T19:58:00'
                  - income: 8.74
                    roi: 36.74
                    date: '2025-07-11T20:58:00'
                  - income: 8.76
                    roi: 36.76
                    date: '2025-07-11T21:58:00'
                  - income: 8.76
                    roi: 36.76
                    date: '2025-07-11T22:58:00'
                  - income: 8.76
                    roi: 36.77
                    date: '2025-07-11T23:58:00'
                  - income: 8.77
                    roi: 36.8
                    date: '2025-07-12T00:58:00'
                  - income: 8.79
                    roi: 36.87
                    date: '2025-07-12T01:58:00'
                  - income: 8.79
                    roi: 36.89
                    date: '2025-07-12T02:58:00'
                  - income: 8.79
                    roi: 36.91
                    date: '2025-07-12T03:58:00'
                  - income: 8.79
                    roi: 36.86
                    date: '2025-07-12T04:58:00'
                  - income: 8.79
                    roi: 36.81
                    date: '2025-07-12T05:58:00'
                  - income: 8.79
                    roi: 36.81
                    date: '2025-07-12T06:58:00'
                  - income: 8.79
                    roi: 36.84
                    date: '2025-07-12T07:58:00'
                  - income: 8.78
                    roi: 36.78
                    date: '2025-07-12T08:58:00'
                  - income: 8.78
                    roi: 36.77
                    date: '2025-07-12T09:58:00'
                  - income: 8.78
                    roi: 36.76
                    date: '2025-07-12T10:58:00'
                  - income: 8.78
                    roi: 36.76
                    date: '2025-07-12T11:58:00'
                  - income: 8.78
                    roi: 36.77
                    date: '2025-07-12T12:58:00'
                  - income: 8.78
                    roi: 36.78
                    date: '2025-07-12T13:58:00'
                  - income: 8.78
                    roi: 36.72
                    date: '2025-07-12T14:58:00'
                  - income: 8.78
                    roi: 36.73
                    date: '2025-07-12T15:58:00'
                  - income: 8.78
                    roi: 36.69
                    date: '2025-07-12T16:58:00'
                  - income: 8.78
                    roi: 36.68
                    date: '2025-07-12T17:58:00'
                  - income: 8.79
                    roi: 36.75
                    date: '2025-07-12T18:58:00'
                  - income: 8.8
                    roi: 36.77
                    date: '2025-07-12T19:58:00'
                  - income: 8.81
                    roi: 36.73
                    date: '2025-07-12T20:58:00'
                  - income: 8.81
                    roi: 36.79
                    date: '2025-07-12T21:58:00'
                  - income: 8.82
                    roi: 36.74
                    date: '2025-07-12T22:58:00'
                  - income: 8.82
                    roi: 36.8
                    date: '2025-07-12T23:58:00'
                  - income: 8.83
                    roi: 36.83
                    date: '2025-07-13T00:58:00'
                  - income: 8.83
                    roi: 36.79
                    date: '2025-07-13T01:58:00'
                  - income: 8.83
                    roi: 36.64
                    date: '2025-07-13T02:58:00'
                  - income: 8.83
                    roi: 36.62
                    date: '2025-07-13T03:58:00'
                  - income: 8.83
                    roi: 36.79
                    date: '2025-07-13T04:58:00'
                  - income: 8.83
                    roi: 36.61
                    date: '2025-07-13T05:58:00'
                  - income: 8.83
                    roi: 36.63
                    date: '2025-07-13T06:58:00'
                  - income: 8.83
                    roi: 36.64
                    date: '2025-07-13T07:58:00'
                  - income: 8.84
                    roi: 36.65
                    date: '2025-07-13T08:58:00'
                  - income: 8.83
                    roi: 36.58
                    date: '2025-07-13T09:58:00'
                  - income: 8.83
                    roi: 36.61
                    date: '2025-07-13T10:58:00'
                  - income: 8.83
                    roi: 36.5
                    date: '2025-07-13T11:58:00'
                  - income: 8.84
                    roi: 36.53
                    date: '2025-07-13T12:58:00'
                  - income: 8.83
                    roi: 36.09
                    date: '2025-07-13T13:58:00'
                  - income: 8.83
                    roi: 36.18
                    date: '2025-07-13T14:58:00'
                  - income: 8.82
                    roi: 36.17
                    date: '2025-07-13T15:58:00'
                  - income: 8.8
                    roi: 36.07
                    date: '2025-07-13T16:58:00'
                  - income: 8.81
                    roi: 36.07
                    date: '2025-07-13T17:58:00'
                  - income: 8.8
                    roi: 36.07
                    date: '2025-07-13T18:58:00'
                  - income: 8.8
                    roi: 36.09
                    date: '2025-07-13T19:58:00'
                  - income: 8.81
                    roi: 36.13
                    date: '2025-07-13T20:58:00'
                  - income: 8.8
                    roi: 36.11
                    date: '2025-07-13T21:58:00'
                  - income: 8.81
                    roi: 36.18
                    date: '2025-07-13T22:58:00'
                  - income: 8.81
                    roi: 36.18
                    date: '2025-07-13T23:58:00'
                  - income: 8.81
                    roi: 36.11
                    date: '2025-07-14T00:58:00'
                  - income: 8.82
                    roi: 36.13
                    date: '2025-07-14T01:58:00'
                  - income: 8.83
                    roi: 36.2
                    date: '2025-07-14T02:58:00'
                  - income: 8.83
                    roi: 36.15
                    date: '2025-07-14T03:58:00'
                  - income: 8.83
                    roi: 36.16
                    date: '2025-07-14T04:58:00'
                  - income: 8.83
                    roi: 36.19
                    date: '2025-07-14T05:58:00'
                  - income: 8.83
                    roi: 36.19
                    date: '2025-07-14T06:58:00'
                  - income: 8.82
                    roi: 36.18
                    date: '2025-07-14T07:58:00'
                  - income: 8.83
                    roi: 36.17
                    date: '2025-07-14T08:58:00'
                  - income: 8.84
                    roi: 36.22
                    date: '2025-07-14T09:58:00'
                  - income: 8.83
                    roi: 36.24
                    date: '2025-07-14T10:58:00'
                  - income: 8.83
                    roi: 36.29
                    date: '2025-07-14T11:58:00'
                  - income: 8.84
                    roi: 36.25
                    date: '2025-07-14T12:58:00'
                  - income: 8.86
                    roi: 36.31
                    date: '2025-07-14T13:58:00'
                  - income: 8.87
                    roi: 36.37
                    date: '2025-07-14T14:58:00'
                  - income: 8.86
                    roi: 36.35
                    date: '2025-07-14T15:58:00'
                  - income: 8.84
                    roi: 36.29
                    date: '2025-07-14T16:58:00'
                  - income: 8.84
                    roi: 36.28
                    date: '2025-07-14T17:58:00'
                  - income: 8.84
                    roi: 36.36
                    date: '2025-07-14T18:58:00'
                  - income: 8.84
                    roi: 36.26
                    date: '2025-07-14T19:58:00'
                  - income: 8.83
                    roi: 36.24
                    date: '2025-07-14T20:58:00'
                  - income: 8.83
                    roi: 36.23
                    date: '2025-07-14T21:58:00'
                  - income: 8.83
                    roi: 36.23
                    date: '2025-07-14T22:58:00'
                  - income: 8.84
                    roi: 36.31
                    date: '2025-07-14T23:58:00'
                  - income: 8.85
                    roi: 36.34
                    date: '2025-07-15T00:58:00'
                  - income: 8.86
                    roi: 36.36
                    date: '2025-07-15T01:58:00'
                  - income: 8.86
                    roi: 36.4
                    date: '2025-07-15T02:58:00'
                  - income: 8.87
                    roi: 36.39
                    date: '2025-07-15T03:58:00'
                  - income: 8.87
                    roi: 36.4
                    date: '2025-07-15T04:58:00'
                  - income: 8.87
                    roi: 36.41
                    date: '2025-07-15T05:58:00'
                  - income: 8.87
                    roi: 36.42
                    date: '2025-07-15T06:58:00'
                  - income: 8.87
                    roi: 36.41
                    date: '2025-07-15T07:58:00'
                  - income: 8.86
                    roi: 36.45
                    date: '2025-07-15T08:58:00'
                  - income: 8.85
                    roi: 36.4
                    date: '2025-07-15T09:58:00'
                  - income: 8.85
                    roi: 36.27
                    date: '2025-07-15T10:58:00'
                  - income: 8.85
                    roi: 36.26
                    date: '2025-07-15T11:58:00'
                  - income: 8.84
                    roi: 36.26
                    date: '2025-07-15T12:58:00'
                  - income: 8.86
                    roi: 36.46
                    date: '2025-07-15T13:58:00'
                  - income: 8.84
                    roi: 36.26
                    date: '2025-07-15T14:58:00'
                  - income: 8.85
                    roi: 36.27
                    date: '2025-07-15T15:58:00'
                  - income: 8.84
                    roi: 36.26
                    date: '2025-07-15T16:58:00'
                  - income: 8.84
                    roi: 36.25
                    date: '2025-07-15T17:58:00'
                  - income: 8.84
                    roi: 36.23
                    date: '2025-07-15T18:58:00'
                  - income: 8.84
                    roi: 36.24
                    date: '2025-07-15T19:58:00'
                  - income: 8.85
                    roi: 36.31
                    date: '2025-07-15T20:58:00'
                  - income: 8.86
                    roi: 36.38
                    date: '2025-07-15T21:58:00'
                  - income: 8.86
                    roi: 36.4
                    date: '2025-07-15T22:58:00'
                  - income: 8.86
                    roi: 36.4
                    date: '2025-07-15T23:58:00'
                  - income: 8.87
                    roi: 36.43
                    date: '2025-07-16T00:58:00'
                  - income: 8.9
                    roi: 36.49
                    date: '2025-07-16T01:58:00'
                  - income: 8.9
                    roi: 36.49
                    date: '2025-07-16T02:58:00'
                  - income: 8.9
                    roi: 36.47
                    date: '2025-07-16T03:58:00'
                  - income: 8.89
                    roi: 36.46
                    date: '2025-07-16T04:58:00'
                  - income: 8.9
                    roi: 36.47
                    date: '2025-07-16T05:58:00'
                  - income: 8.89
                    roi: 36.48
                    date: '2025-07-16T06:58:00'
                  - income: 8.89
                    roi: 36.46
                    date: '2025-07-16T07:58:00'
                  - income: 8.88
                    roi: 36.41
                    date: '2025-07-16T08:58:00'
                  - income: 8.85
                    roi: 36.31
                    date: '2025-07-16T09:58:00'
                  - income: 8.82
                    roi: 36.26
                    date: '2025-07-16T10:58:00'
                  - income: 8.8
                    roi: 36.18
                    date: '2025-07-16T11:58:00'
                  - income: 8.2
                    roi: 33.8
                    date: '2025-07-16T12:58:00'
                  - income: 8.76
                    roi: 36.19
                    date: '2025-07-16T13:58:00'
                  - income: 8.68
                    roi: 36.03
                    date: '2025-07-16T14:58:00'
                  - income: 8.63
                    roi: 36.5
                    date: '2025-07-16T15:58:00'
                  - income: 8.61
                    roi: 36.25
                    date: '2025-07-16T16:58:00'
                  - income: 8.59
                    roi: 36.16
                    date: '2025-07-16T17:58:00'
                  - income: 8.6
                    roi: 35.77
                    date: '2025-07-16T18:58:00'
                  - income: 8.61
                    roi: 35.91
                    date: '2025-07-16T19:58:00'
                  - income: 8.61
                    roi: 35.88
                    date: '2025-07-16T20:58:00'
                  - income: 8.6
                    roi: 35.85
                    date: '2025-07-16T21:58:00'
                  - income: 8.59
                    roi: 35.82
                    date: '2025-07-16T22:58:00'
                  - income: 8.58
                    roi: 35.79
                    date: '2025-07-16T23:58:00'
                  - income: 8.52
                    roi: 35.79
                    date: '2025-07-17T00:58:00'
                  - income: 8.51
                    roi: 35.88
                    date: '2025-07-17T01:58:00'
                  - income: 8.52
                    roi: 36.11
                    date: '2025-07-17T02:58:00'
                  - income: 8.52
                    roi: 36.12
                    date: '2025-07-17T03:58:00'
                  - income: 8.53
                    roi: 36.14
                    date: '2025-07-17T04:58:00'
                  - income: 8.52
                    roi: 36.26
                    date: '2025-07-17T05:58:00'
                  - income: 8.52
                    roi: 36.16
                    date: '2025-07-17T06:58:00'
                  - income: 8.52
                    roi: 36.6
                    date: '2025-07-17T07:58:00'
                  - income: 8.5
                    roi: 36.02
                    date: '2025-07-17T08:58:00'
                  - income: 8.41
                    roi: 35.8
                    date: '2025-07-17T09:58:00'
                  - income: 8.26
                    roi: 35.39
                    date: '2025-07-17T10:58:00'
                  - income: 8.19
                    roi: 35.45
                    date: '2025-07-17T11:58:00'
                  - income: 8.23
                    roi: 35.56
                    date: '2025-07-17T12:58:00'
                  - income: 8.28
                    roi: 35.66
                    date: '2025-07-17T13:58:00'
                  - income: 8.28
                    roi: 35.61
                    date: '2025-07-17T14:58:00'
                  - income: 8.25
                    roi: 35.57
                    date: '2025-07-17T15:58:00'
                  - income: 8.22
                    roi: 35.47
                    date: '2025-07-17T16:58:00'
                  - income: 8.18
                    roi: 35.06
                    date: '2025-07-17T17:58:00'
                  - income: 8.16
                    roi: 34.91
                    date: '2025-07-17T18:58:00'
                  - income: 8.15
                    roi: 34.88
                    date: '2025-07-17T19:58:00'
                  - income: 8.13
                    roi: 34.81
                    date: '2025-07-17T20:58:00'
                  - income: 8.1
                    roi: 34.78
                    date: '2025-07-17T21:58:00'
                  - income: 8.22
                    roi: 35.1
                    date: '2025-07-17T22:58:00'
                  - income: 8.33
                    roi: 35.29
                    date: '2025-07-17T23:58:00'
                  - income: 8.34
                    roi: 35.23
                    date: '2025-07-18T00:58:00'
                  - income: 8.35
                    roi: 35.31
                    date: '2025-07-18T01:58:00'
                  - income: 8.37
                    roi: 35.22
                    date: '2025-07-18T02:58:00'
                  - income: 8.37
                    roi: 35.23
                    date: '2025-07-18T03:58:00'
                  - income: 8.36
                    roi: 35.21
                    date: '2025-07-18T04:58:00'
                  - income: 8.36
                    roi: 35.2
                    date: '2025-07-18T05:58:00'
                  - income: 8.36
                    roi: 35.21
                    date: '2025-07-18T06:58:00'
                  - income: 8.35
                    roi: 35.19
                    date: '2025-07-18T07:58:00'
                  - income: 8.35
                    roi: 35.23
                    date: '2025-07-18T08:58:00'
                  - income: 8.35
                    roi: 35.23
                    date: '2025-07-18T09:58:00'
                  - income: 8.35
                    roi: 35.25
                    date: '2025-07-18T10:58:00'
                  - income: 8.35
                    roi: 35.23
                    date: '2025-07-18T11:58:00'
                  - income: 8.35
                    roi: 35.25
                    date: '2025-07-18T12:58:00'
                  - income: 8.35
                    roi: 35.27
                    date: '2025-07-18T13:58:00'
                  - income: 8.33
                    roi: 35.14
                    date: '2025-07-18T14:58:00'
                  - income: 8.31
                    roi: 35.05
                    date: '2025-07-18T15:58:00'
                  - income: 8.29
                    roi: 34.99
                    date: '2025-07-18T16:58:00'
                  - income: 8.27
                    roi: 34.83
                    date: '2025-07-18T17:58:00'
                  - income: 8.28
                    roi: 34.86
                    date: '2025-07-18T18:58:00'
                  - income: 8.28
                    roi: 34.71
                    date: '2025-07-18T19:58:00'
                  - income: 8.28
                    roi: 34.5
                    date: '2025-07-18T20:58:00'
                  - income: 8.27
                    roi: 34.26
                    date: '2025-07-18T21:58:00'
                  - income: 8.27
                    roi: 34.34
                    date: '2025-07-18T22:58:00'
                  - income: 8.27
                    roi: 34.34
                    date: '2025-07-18T23:58:00'
                  - income: 8.26
                    roi: 34.3
                    date: '2025-07-19T00:58:00'
                  - income: 8.27
                    roi: 34.32
                    date: '2025-07-19T01:58:00'
                  - income: 8.27
                    roi: 34.45
                    date: '2025-07-19T02:58:00'
                  - income: 8.27
                    roi: 34.46
                    date: '2025-07-19T03:58:00'
                  - income: 8.27
                    roi: 34.52
                    date: '2025-07-19T04:58:00'
                  - income: 8.27
                    roi: 34.47
                    date: '2025-07-19T05:58:00'
                  - income: 8.27
                    roi: 34.45
                    date: '2025-07-19T06:58:00'
                  - income: 8.26
                    roi: 34.31
                    date: '2025-07-19T07:58:00'
                  - income: 8.26
                    roi: 34.32
                    date: '2025-07-19T08:58:00'
                  - income: 8.26
                    roi: 34.36
                    date: '2025-07-19T09:58:00'
                  - income: 8.25
                    roi: 34.32
                    date: '2025-07-19T10:58:00'
                  - income: 8.24
                    roi: 34.3
                    date: '2025-07-19T11:58:00'
                  - income: 8.23
                    roi: 34.28
                    date: '2025-07-19T12:58:00'
                  - income: 8.22
                    roi: 34.28
                    date: '2025-07-19T13:58:00'
                  - income: 8.2
                    roi: 34.19
                    date: '2025-07-19T14:58:00'
                  - income: 8.17
                    roi: 34.08
                    date: '2025-07-19T15:58:00'
                  - income: 8.15
                    roi: 33.97
                    date: '2025-07-19T16:58:00'
                  - income: 8.15
                    roi: 33.99
                    date: '2025-07-19T17:58:00'
                  - income: 8.14
                    roi: 34.06
                    date: '2025-07-19T18:58:00'
                  - income: 8.13
                    roi: 33.96
                    date: '2025-07-19T19:58:00'
                  - income: 8.13
                    roi: 33.96
                    date: '2025-07-19T20:58:00'
                  - income: 8.11
                    roi: 34.03
                    date: '2025-07-19T21:58:00'
                  - income: 8.11
                    roi: 34.01
                    date: '2025-07-19T22:58:00'
                  - income: 8.12
                    roi: 34.11
                    date: '2025-07-19T23:58:00'
                  - income: 8.1
                    roi: 33.85
                    date: '2025-07-20T00:58:00'
                  - income: 8.1
                    roi: 33.86
                    date: '2025-07-20T01:58:00'
                  - income: 8.11
                    roi: 33.85
                    date: '2025-07-20T02:58:00'
                  - income: 8.1
                    roi: 33.83
                    date: '2025-07-20T03:58:00'
                  - income: 8.1
                    roi: 33.86
                    date: '2025-07-20T04:58:00'
                  - income: 8.1
                    roi: 33.88
                    date: '2025-07-20T05:58:00'
                  - income: 8.1
                    roi: 33.89
                    date: '2025-07-20T06:58:00'
                  - income: 8.1
                    roi: 33.92
                    date: '2025-07-20T07:58:00'
                  - income: 8.1
                    roi: 33.91
                    date: '2025-07-20T08:58:00'
                  - income: 8.08
                    roi: 33.83
                    date: '2025-07-20T09:58:00'
                  - income: 8.07
                    roi: 33.72
                    date: '2025-07-20T10:58:00'
                  - income: 8.05
                    roi: 33.68
                    date: '2025-07-20T11:58:00'
                  - income: 8.02
                    roi: 33.45
                    date: '2025-07-20T12:58:00'
                  - income: 8
                    roi: 33.42
                    date: '2025-07-20T13:58:00'
                  - income: 8
                    roi: 33.46
                    date: '2025-07-20T14:58:00'
                  - income: 8
                    roi: 33.46
                    date: '2025-07-20T15:58:00'
                  - income: 7.94
                    roi: 33.35
                    date: '2025-07-20T16:58:00'
                  - income: 7.93
                    roi: 33.25
                    date: '2025-07-20T17:58:00'
                  - income: 7.91
                    roi: 33.39
                    date: '2025-07-20T18:58:00'
                  - income: 7.89
                    roi: 33.31
                    date: '2025-07-20T19:58:00'
                  - income: 7.89
                    roi: 33.28
                    date: '2025-07-20T20:58:00'
                  - income: 7.88
                    roi: 33.27
                    date: '2025-07-20T21:58:00'
                  - income: 7.87
                    roi: 33.26
                    date: '2025-07-20T22:58:00'
                  - income: 7.85
                    roi: 33.43
                    date: '2025-07-20T23:58:00'
                  - income: 7.85
                    roi: 33.48
                    date: '2025-07-21T00:58:00'
                  - income: 7.85
                    roi: 33.48
                    date: '2025-07-21T01:58:00'
                  - income: 7.84
                    roi: 33.4
                    date: '2025-07-21T02:58:00'
                  - income: 7.84
                    roi: 33.4
                    date: '2025-07-21T03:58:00'
                  - income: 7.84
                    roi: 33.39
                    date: '2025-07-21T04:58:00'
                  - income: 7.83
                    roi: 33.34
                    date: '2025-07-21T05:58:00'
                  - income: 7.83
                    roi: 33.33
                    date: '2025-07-21T06:58:00'
                  - income: 7.81
                    roi: 33.26
                    date: '2025-07-21T07:58:00'
                  - income: 7.81
                    roi: 33.27
                    date: '2025-07-21T08:58:00'
                  - income: 7.8
                    roi: 33.24
                    date: '2025-07-21T09:58:00'
                  - income: 7.77
                    roi: 33.21
                    date: '2025-07-21T10:58:00'
                  - income: 7.74
                    roi: 33.1
                    date: '2025-07-21T11:58:00'
                  - income: 7.64
                    roi: 32.64
                    date: '2025-07-21T12:58:00'
                  - income: 7.55
                    roi: 32.36
                    date: '2025-07-21T13:58:00'
                  - income: 7.41
                    roi: 31.94
                    date: '2025-07-21T14:58:00'
                  - income: 7.29
                    roi: 31.89
                    date: '2025-07-21T15:58:00'
                  - income: 7.17
                    roi: 31.61
                    date: '2025-07-21T16:58:00'
                  - income: 7.3
                    roi: 32.27
                    date: '2025-07-21T17:58:00'
                  - income: 7.41
                    roi: 32.95
                    date: '2025-07-21T18:58:00'
                  - income: 7.42
                    roi: 32.97
                    date: '2025-07-21T19:58:00'
                  - income: 7.43
                    roi: 32.6
                    date: '2025-07-21T20:58:00'
                  - income: 7.4
                    roi: 32.5
                    date: '2025-07-21T21:58:00'
                  - income: 7.39
                    roi: 32.45
                    date: '2025-07-21T22:58:00'
                  - income: 7.38
                    roi: 32.23
                    date: '2025-07-21T23:58:00'
                  - income: 7.39
                    roi: 32.29
                    date: '2025-07-22T00:58:00'
                  - income: 7.38
                    roi: 32.31
                    date: '2025-07-22T01:58:00'
                  - income: 7.37
                    roi: 32.29
                    date: '2025-07-22T02:58:00'
                  - income: 7.38
                    roi: 32.39
                    date: '2025-07-22T03:58:00'
                  - income: 7.38
                    roi: 32.4
                    date: '2025-07-22T04:58:00'
                  - income: 7.38
                    roi: 32.41
                    date: '2025-07-22T05:58:00'
                  - income: 7.39
                    roi: 32.45
                    date: '2025-07-22T06:58:00'
                  - income: 7.38
                    roi: 32.44
                    date: '2025-07-22T07:58:00'
                  - income: 7.39
                    roi: 32.47
                    date: '2025-07-22T08:58:00'
                  - income: 7.37
                    roi: 32.4
                    date: '2025-07-22T09:58:00'
                  - income: 7.36
                    roi: 32.41
                    date: '2025-07-22T10:58:00'
                  - income: 7.34
                    roi: 32.26
                    date: '2025-07-22T11:58:00'
                  - income: 7.36
                    roi: 32.37
                    date: '2025-07-22T12:58:00'
                  - income: 7.37
                    roi: 32.4
                    date: '2025-07-22T13:58:00'
                  - income: 7.4
                    roi: 32.52
                    date: '2025-07-22T14:58:00'
                  - income: 7.39
                    roi: 32.5
                    date: '2025-07-22T15:58:00'
                  - income: 7.45
                    roi: 32.71
                    date: '2025-07-22T16:58:00'
                  - income: 7.49
                    roi: 32.61
                    date: '2025-07-22T17:58:00'
                  - income: 7.53
                    roi: 32.73
                    date: '2025-07-22T18:58:00'
                  - income: 7.55
                    roi: 32.59
                    date: '2025-07-22T19:58:00'
                  - income: 7.59
                    roi: 32.78
                    date: '2025-07-22T20:58:00'
                  - income: 7.65
                    roi: 33.03
                    date: '2025-07-22T21:58:00'
                  - income: 7.68
                    roi: 33.03
                    date: '2025-07-22T22:58:00'
                  - income: 7.71
                    roi: 33.19
                    date: '2025-07-22T23:58:00'
                  - income: 7.72
                    roi: 33.27
                    date: '2025-07-23T00:58:00'
                  - income: 7.73
                    roi: 33.32
                    date: '2025-07-23T01:58:00'
                  - income: 7.74
                    roi: 33.34
                    date: '2025-07-23T02:58:00'
                  - income: 7.74
                    roi: 33.33
                    date: '2025-07-23T03:58:00'
                  - income: 7.74
                    roi: 33.31
                    date: '2025-07-23T04:58:00'
                  - income: 7.73
                    roi: 33.29
                    date: '2025-07-23T05:58:00'
                  - income: 7.73
                    roi: 33.31
                    date: '2025-07-23T06:58:00'
                  - income: 7.73
                    roi: 33.33
                    date: '2025-07-23T07:58:00'
                  - income: 7.74
                    roi: 33.31
                    date: '2025-07-23T08:58:00'
                  - income: 7.73
                    roi: 33.28
                    date: '2025-07-23T09:58:00'
                  - income: 7.71
                    roi: 33.25
                    date: '2025-07-23T10:58:00'
                  - income: 7.7
                    roi: 33.21
                    date: '2025-07-23T11:58:00'
                  - income: 7.71
                    roi: 33.24
                    date: '2025-07-23T12:58:00'
                  - income: 7.7
                    roi: 33.25
                    date: '2025-07-23T13:58:00'
                  - income: 7.71
                    roi: 33.29
                    date: '2025-07-23T14:58:00'
                  - income: 7.7
                    roi: 33.34
                    date: '2025-07-23T15:58:00'
                  - income: 7.66
                    roi: 33.31
                    date: '2025-07-23T16:58:00'
                  - income: 7.66
                    roi: 33.32
                    date: '2025-07-23T17:58:00'
                  - income: 7.64
                    roi: 33.18
                    date: '2025-07-23T18:58:00'
                  - income: 7.64
                    roi: 33.38
                    date: '2025-07-23T19:58:00'
                  - income: 7.64
                    roi: 33.28
                    date: '2025-07-23T20:58:00'
                  - income: 7.65
                    roi: 33.25
                    date: '2025-07-23T21:58:00'
                  - income: 7.65
                    roi: 33.16
                    date: '2025-07-23T22:58:00'
                  - income: 7.66
                    roi: 33
                    date: '2025-07-23T23:58:00'
                  - income: 7.67
                    roi: 33.06
                    date: '2025-07-24T00:58:00'
                  - income: 7.67
                    roi: 33.06
                    date: '2025-07-24T01:58:00'
                  - income: 7.68
                    roi: 33.08
                    date: '2025-07-24T02:58:00'
                  - income: 7.69
                    roi: 33.14
                    date: '2025-07-24T03:58:00'
                  - income: 7.68
                    roi: 33.13
                    date: '2025-07-24T04:58:00'
                  - income: 7.68
                    roi: 33.15
                    date: '2025-07-24T05:58:00'
                  - income: 7.69
                    roi: 33.42
                    date: '2025-07-24T06:58:00'
                  - income: 7.68
                    roi: 33.14
                    date: '2025-07-24T07:58:00'
                  - income: 7.68
                    roi: 33.17
                    date: '2025-07-24T08:58:00'
                  - income: 7.67
                    roi: 33.12
                    date: '2025-07-24T09:58:00'
                  - income: 7.67
                    roi: 33.12
                    date: '2025-07-24T10:58:00'
                  - income: 7.66
                    roi: 33.31
                    date: '2025-07-24T11:58:00'
                  - income: 7.65
                    roi: 33.12
                    date: '2025-07-24T12:58:00'
                  - income: 7.65
                    roi: 33.15
                    date: '2025-07-24T13:58:00'
                  - income: 7.66
                    roi: 33.22
                    date: '2025-07-24T14:58:00'
                  - income: 7.64
                    roi: 33.22
                    date: '2025-07-24T15:58:00'
                  - income: 7.64
                    roi: 33.18
                    date: '2025-07-24T16:58:00'
                  - income: 7.66
                    roi: 33.2
                    date: '2025-07-24T17:58:00'
                  - income: 7.67
                    roi: 33.22
                    date: '2025-07-24T18:58:00'
                  - income: 7.7
                    roi: 33.29
                    date: '2025-07-24T19:58:00'
                  - income: 7.72
                    roi: 33.28
                    date: '2025-07-24T20:58:00'
                  - income: 7.72
                    roi: 33.31
                    date: '2025-07-24T21:58:00'
                  - income: 7.73
                    roi: 33.34
                    date: '2025-07-24T22:58:00'
                  - income: 7.74
                    roi: 33.4
                    date: '2025-07-24T23:58:00'
                  - income: 7.76
                    roi: 33.39
                    date: '2025-07-25T00:58:00'
                  - income: 7.76
                    roi: 33.42
                    date: '2025-07-25T01:58:00'
                  - income: 7.77
                    roi: 33.77
                    date: '2025-07-25T02:58:00'
                  - income: 7.76
                    roi: 33.42
                    date: '2025-07-25T03:58:00'
                  - income: 7.76
                    roi: 33.43
                    date: '2025-07-25T04:58:00'
                  - income: 7.76
                    roi: 33.42
                    date: '2025-07-25T05:58:00'
                  - income: 7.76
                    roi: 33.43
                    date: '2025-07-25T06:58:00'
                  - income: 7.76
                    roi: 33.44
                    date: '2025-07-25T07:58:00'
                  - income: 7.76
                    roi: 33.47
                    date: '2025-07-25T08:58:00'
                  - income: 7.77
                    roi: 33.45
                    date: '2025-07-25T09:58:00'
                  - income: 7.77
                    roi: 33.44
                    date: '2025-07-25T10:58:00'
                  - income: 7.75
                    roi: 33.4
                    date: '2025-07-25T11:58:00'
                  - income: 7.77
                    roi: 33.48
                    date: '2025-07-25T12:58:00'
                  - income: 7.78
                    roi: 33.69
                    date: '2025-07-25T13:58:00'
                  - income: 7.77
                    roi: 33.51
                    date: '2025-07-25T14:58:00'
                  - income: 7.78
                    roi: 33.5
                    date: '2025-07-25T15:58:00'
                  - income: 7.78
                    roi: 33.51
                    date: '2025-07-25T16:58:00'
          headers: {}
          x-apifox-name: 成功
      security: []
      x-apifox-folder: 接口详情/ 武器箱数据
      x-apifox-status: released
      x-run-in-apifox: https://app.apifox.com/web/project/4711104/apis/api-327163706-run
components:
  schemas: {}
  securitySchemes: {}
servers:
  - url: https://api.csqaq.com
    description: 正式环境
security: []

```
