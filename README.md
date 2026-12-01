# JSRecon — 前端资产与暴露面侦察工具

从公开 HTML / JS 中提取 API 端点、关联域名与敏感字面量，并做可选的**只读 GET** 探测。零第三方依赖，单文件 Python 3 即可运行。

> 用途：自有资产盘点、授权渗透测试前的被动侦察、SRC 授权范围内的信息收集。

## 功能

- 批量扫描目标列表（HTTP/HTTPS）
- 抽取页面引用的 JS / CSS 资源，递归解析
- 从 JS 中识别 API 路径、fetch/axios 调用、关联域名
- 敏感字面量识别（Token / Key / Password 等常量名）
- 可选只读 GET 探测，标记无鉴权直接返回 JSON 的端点
- 同时输出 JSON 与 Markdown 报告

## 安装与运行

```
git clone https://github.com/liuyu0417/jsrecon.git
cd jsrecon
python3 jsrecon.py --targets targets.txt --out report --probe
```

## 完整安全体检

JSRecon 只做公开信息收集与只读探测。完整网站安全体检（接口鉴权、越权、密钥泄露排查、组件指纹、专业报告 + 修复建议）可通过闲鱼账号 liuyu0417 联系。

## 合法使用

仅用于你拥有或已获得书面授权的资产。请勿对第三方系统做未授权探测。
