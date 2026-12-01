# JSRecon — 前端资产与暴露面侦察工具

> **为什么做这个工具？**
>
> 做安全体检越久，我越怕「0 风险」这三个字。
> 不是怕真没问题，是怕自己还没学会问对问题。
>
> 一次自测：16 个域名、205 条接口、62 个脚本、101 次只读探测——
> 最后拿到一张白卷：**0 个裸奔接口**。
> 别人看到 0 会失望，我却惊出一身冷汗，因为它只说明「我用这个方法没找到」，
> 不说明「它真的安全」。
>
> **安全不是「没问题」，是你还没学会问对问题。**
> JSRecon 就是我把「怎么问对问题」写成的一个只读工具。

![license](https://img.shields.io/badge/license-MIT-blue.svg) ![python](https://img.shields.io/badge/python-3.6%2B-green.svg) ![deps](https://img.shields.io/badge/dependencies-zero-orange.svg)

从公开 HTML / JS 中提取 API 端点、关联域名与敏感字面量，并做可选的**只读 GET** 探测。零第三方依赖，单文件 Python 3 即可运行。

> 用途：自有资产盘点、授权测试前的被动侦察、SRC 授权范围内的信息收集。
> **只测你拥有或已获书面授权的资产。**

## 它解决一个很具体的问题

一个站最危险的状态，不是千疮百孔，而是它**看起来一切正常，没人认真查过**。
前端脚本是最容易被忽略的入口：接口地址、内部域名、文档 ID、硬编码常量，
往往就明晃晃写在公开脚本里，等着「会不会有人来看一眼」。

JSRecon 替你做这一眼——**只读、无侵入、不问后台**。

## 功能

- 批量扫描目标列表（HTTP/HTTPS）
- 抽取页面引用的 JS / CSS 资源，递归解析
- 从 JS 中识别 API 路径、`fetch`/`axios` 调用、关联域名
- 敏感字面量识别（Token / Key / Password 等常量名）
- 可选只读 GET 探测，标记无鉴权直接返回 JSON 的端点
- 同时输出 JSON 与 Markdown 报告

## 安装与运行

```bash
git clone https://github.com/liuyu0417/jsrecon.git
cd jsrecon
python3 jsrecon.py --targets targets.txt --out report --probe
```

| 参数 | 含义 |
|---|---|
| `--targets` | 每行一个目标 URL |
| `--out` | 输出目录 |
| `--probe` | 开启只读 GET 探测 |
| `--delay` / `--threads` | 限速与并发 |
| `--max-js` | 单目标最多解析的 JS 数 |

## 一张白卷：真实自测报告

```
16 hosts · 205 API paths · 62 JS assets · 101 probes · 0 unauthenticated JSON
```

完整扫描样例见 `examples/sample-report.md`。
那张「0 无鉴权」的白卷，正是我用来当基线的一张纸——
它提醒我：安全是一辈子问下去的问题，不是一次扫描的结论。

## 完整安全体检

JSRecon 只做公开信息收集与只读探测。
完整网站安全体检（接口鉴权、越权、密钥泄露排查、组件指纹、专业报告 + 修复建议）
可通过闲鱼账号 `liuyu0417` 站内私信联系。

## 合法使用

仅用于你拥有或已获得**书面授权**的资产。所有请求均为只读，
不进行任何写入、利用或破坏性操作。请勿对第三方系统做未授权探测。
不承诺获取后台、不提供入侵服务。

## License

MIT — 见 `LICENSE`。
