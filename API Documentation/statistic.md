# 获取单件饰品存世量走势

## OpenAPI Specification

```yaml
openapi: 3.0.1
info:
  title: ''
  description: ''
  version: 1.0.0
paths:
  /api/v1/info/good/statistic:
    get:
      summary: 获取单件饰品存世量走势
      deprecated: false
      description: >-
        🥇 获取单件饰品的存世量走势（近180天），需用饰品good_id进行请求，good_id获取接口为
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
                    type: array
                    items:
                      type: object
                      properties:
                        statistic:
                          type: integer
                          title: 存世量
                        created_at:
                          type: string
                          title: 记录时间
                      required:
                        - statistic
                        - created_at
                      x-apifox-orders:
                        - statistic
                        - created_at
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
                msg: Success
                data:
                  - statistic: 29346
                    created_at: '2025-06-20T00:00:00'
                  - statistic: 29346
                    created_at: '2025-06-21T00:00:00'
                  - statistic: 29346
                    created_at: '2025-06-22T00:00:00'
                  - statistic: 29346
                    created_at: '2025-06-23T00:00:00'
                  - statistic: 29346
                    created_at: '2025-06-24T00:00:00'
                  - statistic: 29346
                    created_at: '2025-06-25T00:00:00'
                  - statistic: 29346
                    created_at: '2025-06-26T00:00:00'
                  - statistic: 29346
                    created_at: '2025-06-27T00:00:00'
                  - statistic: 29346
                    created_at: '2025-06-28T00:00:00'
                  - statistic: 29346
                    created_at: '2025-06-29T00:00:00'
                  - statistic: 29346
                    created_at: '2025-06-30T00:00:00'
                  - statistic: 29346
                    created_at: '2025-07-01T00:00:00'
                  - statistic: 29346
                    created_at: '2025-07-02T00:00:00'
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
      x-run-in-apifox: https://app.apifox.com/web/project/4711104/apis/api-366480669-run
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
