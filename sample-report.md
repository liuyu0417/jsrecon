# JSRecon 侦察报告

> 生成时间：2026-12-01 09:38:58　工具版本：v1.0　探测模式：只读GET

## https://agent-training.ngcc.bytedance.com
- 首页：HTTP 200，长度 6323，Server=TLB，标题=欢迎登录
- JS 资源：2 个
  - `https://sf3-scmcdn-cn.feishucdn.com/obj/feishu-static/apaas/ai/force_ac/1.0.0.2438/main.dff92401b17e8bde.js`
  - `https://sf3-scmcdn-cn.feishucdn.com/obj/unpkg/apaas-base/slardar-sdk/0.0.7/dist/index.min.js`
- API 路径：2 个
  - `/app/auth-middle/cookie-authorize`
  - `/app/no-permission`
- 关联域名：`bit.ly`, `formatjs.github.io`, `json-schema.org`, `lf3-short.ibytedapm.com`, `react.dev`, `tanstack.com`, `www.w3.org`
- 鉴权探测（只读 GET）：

  | 状态 | 类型 | 长度 | 端点 |
  |---|---|---|---|
  | 200 | HTML | 6323 | `https://agent-training.ngcc.bytedance.com/app/auth-middle/cookie-authorize` |
  | 200 | HTML | 6323 | `https://agent-training.ngcc.bytedance.com/app/no-permission` |

  **无鉴权 JSON 响应：0 个**

## https://asset.bytedance.com
- 首页：HTTP 200，长度 15797，Server=Tengine，标题=资产助手
- JS 资源：5 个
  - `https://lf-entsol.bytecdn.com/obj/entsol-sp-cdn/entsol/itam/byte/itam-web/web/static/js/5560.341e7176.js`
  - `https://lf-entsol.bytecdn.com/obj/entsol-sp-cdn/entsol/itam/byte/itam-web/web/static/js/index.96d9ac49.js`
  - `https://lf-entsol.bytecdn.com/obj/entsol-sp-cdn/entsol/itam/byte/itam-web/web/static/js/lib-axios.ea1880ca.js`
  - `https://lf-entsol.bytecdn.com/obj/entsol-sp-cdn/entsol/itam/byte/itam-web/web/static/js/lib-react.b0e8db19.js`
  - `https://lf-entsol.bytecdn.com/obj/entsol-sp-cdn/entsol/itam/byte/itam-web/web/static/js/lib-router.0b31e7cd.js`
- API 路径：130 个
  - `/api/auth/dataSource/getDataSourceByKey`
  - `/api/rating/submit/`
  - `/api/v1/cui_sdk/init`
  - `/api/viticonfig/GetFormFieldsList`
  - `/appkeyDetail`
  - `/appkeyList`
  - `/apply`
  - `/itam-proxy`
  - `/itam/api`
  - `/listAccessoryModel`
  - `/listAccessoryType`
  - `/listAllTagColor`
  - `/listApplyAssociatedProject`
  - `/listAssetModelSpuGroupInfo`
  - `/listByManager`
  - `/listByUser`
  - `/listDataExport`
  - `/listDocsMetaInfo`
  - `/listGroupByIDs`
  - `/listMalfunctionType`
  - `/listModelScope`
  - `/listMulti`
  - `/listPartner`
  - `/listRepairPartner`
  - `/listSoftwareAssetModelScope`
  - `/listTagResume`
  - `/user/create`
  - `/user/disable`
  - `/user/edit`
  - `/user/enable`
  - `/user/list`
  - `/user/search`
  - `/v1/accessory`
  - `/v1/accessory/apply`
  - `/v1/accessory/borrow`
  - `/v1/accessory/common/`
  - `/v1/accessory/return`
  - `/v1/accessory/stock`
  - `/v1/accessory/warehousing/detail`
  - `/v1/accessory/warehousing/list`
- 关联域名：`ae.feishu.cn`, `ant.design`, `apaas-dev11640.aedev.feishuapp.cn`, `apaas.feishuapp.cn`, `aplus.bytedance.com`, `applink.feishu.cn`, `applink.larkoffice.com`, `bit.ly`, `bytedance.feishu.cn`, `bytedance.larkoffice.com`, `bytedance.sg.larkoffice.com`, `bytedance.us.larkoffice.com`, `elearning.larkoffice.com`, `fb.me`, `github.com`, `it.bytedance.com`, `itam.arcosite.bytedance.com`, `lf-entsol.bytecdn.com`, `lf3-short.ibytedapm.com`, `lf3-static.bytednsdoc.com`
- 敏感字面量线索：
  - Password = `softwa...rd`
  - Password = `resetP...rd`
- 鉴权探测（只读 GET）：

  | 状态 | 类型 | 长度 | 端点 |
  |---|---|---|---|
  | 404 | HTTP_404 | 0 | `https://asset.bytedance.com/api/auth/dataSource/getDataSourceByKey` |
  | 404 | HTTP_404 | 0 | `https://asset.bytedance.com/api/rating/submit/` |
  | 404 | HTTP_404 | 0 | `https://asset.bytedance.com/api/v1/cui_sdk/init` |
  | 404 | HTTP_404 | 0 | `https://asset.bytedance.com/api/viticonfig/GetFormFieldsList` |
  | 200 | HTML | 15797 | `https://asset.bytedance.com/appkeyDetail` |
  | 200 | HTML | 15797 | `https://asset.bytedance.com/appkeyList` |
  | 200 | HTML | 15797 | `https://asset.bytedance.com/apply` |
  | 200 | HTML | 15797 | `https://asset.bytedance.com/itam-proxy` |
  | 404 | HTTP_404 | 0 | `https://asset.bytedance.com/itam/api` |
  | 200 | HTML | 15797 | `https://asset.bytedance.com/listAccessoryModel` |
  | 200 | HTML | 15797 | `https://asset.bytedance.com/listAccessoryType` |
  | 200 | HTML | 15797 | `https://asset.bytedance.com/listAllTagColor` |
  | 200 | HTML | 15797 | `https://asset.bytedance.com/listApplyAssociatedProject` |
  | 200 | HTML | 15797 | `https://asset.bytedance.com/listAssetModelSpuGroupInfo` |
  | 200 | HTML | 15797 | `https://asset.bytedance.com/listByManager` |
  | 200 | HTML | 15797 | `https://asset.bytedance.com/listByUser` |
  | 200 | HTML | 15797 | `https://asset.bytedance.com/listDataExport` |
  | 200 | HTML | 15797 | `https://asset.bytedance.com/listDocsMetaInfo` |
  | 200 | HTML | 15797 | `https://asset.bytedance.com/listGroupByIDs` |
  | 200 | HTML | 15797 | `https://asset.bytedance.com/listMalfunctionType` |
  | 200 | HTML | 15797 | `https://asset.bytedance.com/listModelScope` |
  | 200 | HTML | 15797 | `https://asset.bytedance.com/listMulti` |
  | 200 | HTML | 15797 | `https://asset.bytedance.com/listPartner` |
  | 200 | HTML | 15797 | `https://asset.bytedance.com/listRepairPartner` |
  | 200 | HTML | 15797 | `https://asset.bytedance.com/listSoftwareAssetModelScope` |
  | 200 | HTML | 15797 | `https://asset.bytedance.com/listTagResume` |
  | 200 | HTML | 15797 | `https://asset.bytedance.com/user/create` |
  | 200 | HTML | 15797 | `https://asset.bytedance.com/user/disable` |
  | 200 | HTML | 15797 | `https://asset.bytedance.com/user/edit` |
  | 200 | HTML | 15797 | `https://asset.bytedance.com/user/enable` |
  | 200 | HTML | 15797 | `https://asset.bytedance.com/user/list` |
  | 200 | HTML | 15797 | `https://asset.bytedance.com/user/search` |
  | 200 | HTML | 15797 | `https://asset.bytedance.com/v1/accessory` |
  | 200 | HTML | 15797 | `https://asset.bytedance.com/v1/accessory/apply` |
  | 200 | HTML | 15797 | `https://asset.bytedance.com/v1/accessory/borrow` |
  | 200 | HTML | 15797 | `https://asset.bytedance.com/v1/accessory/common/` |
  | 200 | HTML | 15797 | `https://asset.bytedance.com/v1/accessory/return` |
  | 200 | HTML | 15797 | `https://asset.bytedance.com/v1/accessory/stock` |
  | 200 | HTML | 15797 | `https://asset.bytedance.com/v1/accessory/warehousing/detail` |
  | 200 | HTML | 15797 | `https://asset.bytedance.com/v1/accessory/warehousing/list` |

  **无鉴权 JSON 响应：0 个**

## https://console.bytedance.com
- 首页：HTTP 200，长度 1899，Server=Tengine，标题=
- JS 资源：0 个
- API 路径：0 个

## https://evalbot.bytedance.com
- 首页：HTTP 200，长度 453，Server=nginx，标题=EvalBot
- JS 资源：1 个
  - `https://evalbot.bytedance.com/assets/index-CC1fQ0Tt.js`
- API 路径：0 个
- 关联域名：`api.dicebear.com`, `beian.miit.gov.cn`, `beian.mps.gov.cn`, `react.dev`, `reactrouter.com`, `www.w3.org`

## https://event.bytedance.com
- 首页：HTTP 200，长度 103，Server=volc-dcdn，标题=
- JS 资源：0 个
- API 路径：0 个

## https://h5player.bytedance.com
- 首页：HTTP 200，长度 30980，Server=Tengine，标题=西瓜播放器
- JS 资源：2 个
  - `https://sf1-cdn-tos.huoshanstatic.com/obj/media-fe/xgplayer_doc3/assets/js/33.58529077.js`
  - `https://sf1-cdn-tos.huoshanstatic.com/obj/media-fe/xgplayer_doc3/assets/js/app.9bdd30af.js`
- API 路径：11 个
  - `/api/`
  - `/api/api.html`
  - `/api/attribute.html`
  - `/api/error.html`
  - `/api/events.html`
  - `/api/hooks.html`
  - `/api/index.html`
  - `/api/sniffer.html`
  - `/api/state.html`
  - `/api/static_api.html`
  - `/api/utils.html`
- 关联域名：`127.0.0.1:8080`, `127.0.0.1:8081`, `github.com`, `lf3-short.ibytedapm.com`, `ricostacruz.com`, `unpkg.byted-static.com`, `v2.h5player.bytedance.com`, `www.w3.org`
- 鉴权探测（只读 GET）：

  | 状态 | 类型 | 长度 | 端点 |
  |---|---|---|---|
  | 200 | HTML | 33913 | `https://h5player.bytedance.com/api/` |
  | 200 | HTML | 70695 | `https://h5player.bytedance.com/api/api.html` |
  | 200 | HTML | 36561 | `https://h5player.bytedance.com/api/attribute.html` |
  | 200 | HTML | 37106 | `https://h5player.bytedance.com/api/error.html` |
  | 200 | HTML | 44386 | `https://h5player.bytedance.com/api/events.html` |
  | 200 | HTML | 47675 | `https://h5player.bytedance.com/api/hooks.html` |
  | 200 | HTML | 33913 | `https://h5player.bytedance.com/api/index.html` |
  | 200 | HTML | 44283 | `https://h5player.bytedance.com/api/sniffer.html` |
  | 200 | HTML | 35484 | `https://h5player.bytedance.com/api/state.html` |
  | 200 | HTML | 33143 | `https://h5player.bytedance.com/api/static_api.html` |
  | 200 | HTML | 35888 | `https://h5player.bytedance.com/api/utils.html` |

  **无鉴权 JSON 响应：0 个**

## https://jinqiu.bytedance.com
- 首页：HTTP 200，长度 52855，Server=Byte-nginx，标题=ByteDance Jin Qiu
- JS 资源：16 个
  - `https://jinqiu.bytedance.com/js/danmuLib.js?v=1.0.13991`
  - `https://jinqiu.bytedance.com/js/script.js?v=1.0.139999992`
  - `https://jinqiu.bytedance.com/js/splitting.min.js`
  - `https://jinqiu.bytedance.com/libs/TextPlugin.min.js`
  - `https://jinqiu.bytedance.com/libs/bootstrap.bundle.min.js`
  - `https://jinqiu.bytedance.com/libs/danmu.umd.js`
  - `https://jinqiu.bytedance.com/libs/detectizr.min.js`
  - `https://jinqiu.bytedance.com/libs/es6-promise.auto.js`
  - `https://jinqiu.bytedance.com/libs/gsap.min.js`
  - `https://jinqiu.bytedance.com/libs/howler.min.js`
  - `https://jinqiu.bytedance.com/libs/jquery.min.js`
  - `https://jinqiu.bytedance.com/libs/lottie-player.js`
  - `https://jinqiu.bytedance.com/libs/modernizr.min.js`
  - `https://jinqiu.bytedance.com/libs/picturefill.min.js`
  - `https://jinqiu.bytedance.com/tour.js`
- API 路径：0 个
- 关联域名：`getbootstrap.com`, `github.com`, `gsap.com`, `raw.githubusercontent.com`

## https://kefu-hl.bytedance.com
- 首页：HTTP 200，长度 30127，Server=Tengine，标题=字节跳动服务中心
- JS 资源：5 个
  - `https://lf3-csp.bytetos.com/obj/ies-csp-resource/ies/kefu/official/static/js/365.7b2d8f56.js`
  - `https://lf3-csp.bytetos.com/obj/ies-csp-resource/ies/kefu/official/static/js/async/178.7b1911b7.js`
  - `https://lf3-csp.bytetos.com/obj/ies-csp-resource/ies/kefu/official/static/js/async/518.a7b983d2.js`
  - `https://lf3-csp.bytetos.com/obj/ies-csp-resource/ies/kefu/official/static/js/async/page.53ac49a0.js`
  - `https://lf3-csp.bytetos.com/obj/ies-csp-resource/ies/kefu/official/static/js/main.292b8b7a.js`
- API 路径：2 个
  - `/v1/list_test`
  - `/webid`
- 关联域名：`a`, `fb.me`, `github.com`, `lf3-short.ibytedapm.com`, `lf3-static.bytednsdoc.com`, `reactjs.org`, `sf16-scmcdn-sg.ibytedtos.com`, `sf16-scmcdn-va.ibytedtos.com`, `www.w3.org`, `z.douyin.com`
- 鉴权探测（只读 GET）：

  | 状态 | 类型 | 长度 | 端点 |
  |---|---|---|---|
  | 200 | HTML | 30158 | `https://kefu-hl.bytedance.com/v1/list_test` |
  | 200 | HTML | 30134 | `https://kefu-hl.bytedance.com/webid` |

  **无鉴权 JSON 响应：0 个**

## https://kefu-lf.bytedance.com
- 首页：HTTP 200，长度 30127，Server=Tengine，标题=字节跳动服务中心
- JS 资源：5 个
  - `https://lf3-csp.bytetos.com/obj/ies-csp-resource/ies/kefu/official/static/js/365.7b2d8f56.js`
  - `https://lf3-csp.bytetos.com/obj/ies-csp-resource/ies/kefu/official/static/js/async/178.7b1911b7.js`
  - `https://lf3-csp.bytetos.com/obj/ies-csp-resource/ies/kefu/official/static/js/async/518.a7b983d2.js`
  - `https://lf3-csp.bytetos.com/obj/ies-csp-resource/ies/kefu/official/static/js/async/page.53ac49a0.js`
  - `https://lf3-csp.bytetos.com/obj/ies-csp-resource/ies/kefu/official/static/js/main.292b8b7a.js`
- API 路径：2 个
  - `/v1/list_test`
  - `/webid`
- 关联域名：`a`, `fb.me`, `github.com`, `lf3-short.ibytedapm.com`, `lf3-static.bytednsdoc.com`, `reactjs.org`, `sf16-scmcdn-sg.ibytedtos.com`, `sf16-scmcdn-va.ibytedtos.com`, `www.w3.org`, `z.douyin.com`
- 鉴权探测（只读 GET）：

  | 状态 | 类型 | 长度 | 端点 |
  |---|---|---|---|
  | 200 | HTML | 30158 | `https://kefu-lf.bytedance.com/v1/list_test` |
  | 200 | HTML | 30134 | `https://kefu-lf.bytedance.com/webid` |

  **无鉴权 JSON 响应：0 个**

## https://kefu-lq.bytedance.com
- 首页：HTTP 200，长度 30127，Server=Tengine，标题=字节跳动服务中心
- JS 资源：5 个
  - `https://lf3-csp.bytetos.com/obj/ies-csp-resource/ies/kefu/official/static/js/365.7b2d8f56.js`
  - `https://lf3-csp.bytetos.com/obj/ies-csp-resource/ies/kefu/official/static/js/async/178.7b1911b7.js`
  - `https://lf3-csp.bytetos.com/obj/ies-csp-resource/ies/kefu/official/static/js/async/518.a7b983d2.js`
  - `https://lf3-csp.bytetos.com/obj/ies-csp-resource/ies/kefu/official/static/js/async/page.53ac49a0.js`
  - `https://lf3-csp.bytetos.com/obj/ies-csp-resource/ies/kefu/official/static/js/main.292b8b7a.js`
- API 路径：2 个
  - `/v1/list_test`
  - `/webid`
- 关联域名：`a`, `fb.me`, `github.com`, `lf3-short.ibytedapm.com`, `lf3-static.bytednsdoc.com`, `reactjs.org`, `sf16-scmcdn-sg.ibytedtos.com`, `sf16-scmcdn-va.ibytedtos.com`, `www.w3.org`, `z.douyin.com`
- 鉴权探测（只读 GET）：

  | 状态 | 类型 | 长度 | 端点 |
  |---|---|---|---|
  | 200 | HTML | 30158 | `https://kefu-lq.bytedance.com/v1/list_test` |
  | 200 | HTML | 30134 | `https://kefu-lq.bytedance.com/webid` |

  **无鉴权 JSON 响应：0 个**

## https://kefu.bytedance.com
- 首页：HTTP 200，长度 30127，Server=Tengine，标题=字节跳动服务中心
- JS 资源：5 个
  - `https://lf3-csp.bytetos.com/obj/ies-csp-resource/ies/kefu/official/static/js/365.7b2d8f56.js`
  - `https://lf3-csp.bytetos.com/obj/ies-csp-resource/ies/kefu/official/static/js/async/178.7b1911b7.js`
  - `https://lf3-csp.bytetos.com/obj/ies-csp-resource/ies/kefu/official/static/js/async/518.a7b983d2.js`
  - `https://lf3-csp.bytetos.com/obj/ies-csp-resource/ies/kefu/official/static/js/async/page.53ac49a0.js`
  - `https://lf3-csp.bytetos.com/obj/ies-csp-resource/ies/kefu/official/static/js/main.292b8b7a.js`
- API 路径：2 个
  - `/v1/list_test`
  - `/webid`
- 关联域名：`a`, `fb.me`, `github.com`, `lf3-short.ibytedapm.com`, `lf3-static.bytednsdoc.com`, `reactjs.org`, `sf16-scmcdn-sg.ibytedtos.com`, `sf16-scmcdn-va.ibytedtos.com`, `www.w3.org`, `z.douyin.com`
- 鉴权探测（只读 GET）：

  | 状态 | 类型 | 长度 | 端点 |
  |---|---|---|---|
  | 200 | HTML | 30158 | `https://kefu.bytedance.com/v1/list_test` |
  | 200 | HTML | 30134 | `https://kefu.bytedance.com/webid` |

  **无鉴权 JSON 响应：0 个**

## https://live.bytedance.com
- 首页：HTTP 200，长度 4559，Server=volc-dcdn，标题=
- JS 资源：0 个
- API 路径：0 个

## https://microapp.bytedance.com
- 首页：HTTP 200，长度 49726，Server=Tengine，标题=抖音小游戏开发者平台 - Creating future with excellent developers
- JS 资源：8 个
  - `https://lf-developer-cdn.open-douyin.com/obj/open-platform-scm/microapp_platform_main/0dbeb30.js`
  - `https://lf-developer-cdn.open-douyin.com/obj/open-platform-scm/microapp_platform_main/2dbbb34.js`
  - `https://lf-developer-cdn.open-douyin.com/obj/open-platform-scm/microapp_platform_main/97276a9.js`
  - `https://lf-developer-cdn.open-douyin.com/obj/open-platform-scm/microapp_platform_main/aeec362.js`
  - `https://lf-headquarters-speed.yhgfb-cn-static.com/obj/rc-client-security/web/glue/1.0.0.23/sdk-glue.js`
  - `https://lf1-cdn-tos.bytegoofy.com/goofy/log-sdk/collect/collect-autotrack-rangers.js`
  - `https://lf3-static.bytednsdoc.com/obj/eden-cn/pldvbnups/security/secsdk/csrf-decrypt-encrypt.js?q=1698032467481`
  - `https://unpkg.byted-static.com/byted-cg/linkchat-sdk/1.0.3/dist/index.umd.js`
- API 路径：54 个
  - `/api/im-session/user/pageUrl-valid`
  - `/app/`
  - `/app/tt`
  - `/app_pay/enable_pay`
  - `/app_pay/enable_pay_info`
  - `/app_pay/get_new_pay_status`
  - `/applist`
  - `/apply_capacity`
  - `/apply_resource`
  - `/apps/app/list`
  - `/user_info/common/v1/web_sdk_init/`
  - `/v1/`
  - `/v1/app/`
  - `/v1/app/apply`
  - `/v1/app/applyinfo`
  - `/v1/app/art_style`
  - `/v1/app/categories`
  - `/v1/app/followMicroAppOps`
  - `/v1/app/new`
  - `/v1/complaint/appeal`
  - `/v1/complaint/complaint`
  - `/v1/complaint/uploadpicture`
  - `/v1/feedback/`
  - `/v1/list`
  - `/v1/list_test`
  - `/v1/template/`
  - `/v1/traffic/`
  - `/v1/transfer/confirm_account`
  - `/v1/transfer/limit_query`
  - `/v1/transfer/list`
  - `/v1/transfer/send_verify_code`
  - `/v1/transfer/start`
  - `/v1/user/game_white_list`
  - `/v1/user/in_uc_list`
  - `/v1/user/qualification`
  - `/v1/user/ssid`
  - `/v1/user/webid`
  - `/v2/`
  - `/v2/app/`
  - `/v2/app/game_category`
- 关联域名：`a`, `ads-useast2a.tiktok.com`, `ads.tiktok.com`, `ads.us.tiktok.com`, `api.feelgood.cn`, `bytedance.feishu.cn`, `console.volcengine.com`, `developer.open-douyin.com`, `developer.toutiao.com`, `feelgood-api-useast2a.tiktok.com`, `feelgood-api.tiktok.com`, `feelgood.tiktokv-us.com`, `fengyuanchen.github.io`, `forum.microapp.bytedance.com`, `github.com`, `lf-c-flwb.bytetos.com`, `lf-cdn-tos.bytescm.com`, `lf-headquarters-speed.yhgfb-cn-static.com`, `lf-rc1.yhgfb-cn-static.com`, `lf-rc2.yhgfb-cn-static.com`
- 敏感字面量线索：
  - Token = `__webp...__`
  - token = `facebo...on`
  - PASSWORD = `SYSRES...RD`
  - TOKEN = `SYSRES...OC`
  - PASSWORD = `SYSRES...DE`
  - PASSWORD = `SYSRES...DE`
  - PASSWORD = `SYSRES...NE`
  - PASSWORD = `SYSRES...ON`
  - Password = `emChan...ne`
  - Password = `emChan...te`
  - Password = `etCert...rd`
  - Token = `ICompo...ry`
  - Token = `FrontE...te`
  - PrivateKey = `Privat...ns`
  - PASSWORD = `DEPEND...ST`
  - password = `passwo...ge`
  - password = `proxy_...me`
  - password = `passwo...me`
- 鉴权探测（只读 GET）：

  | 状态 | 类型 | 长度 | 端点 |
  |---|---|---|---|
  | 401 | HTTP_401 | 43 | `https://microapp.bytedance.com/api/im-session/user/pageUrl-valid` |
  | 200 | HTML | 49726 | `https://microapp.bytedance.com/app/` |
  | 200 | HTML | 49726 | `https://microapp.bytedance.com/app/tt` |
  | 200 | HTML | 59436 | `https://microapp.bytedance.com/app_pay/enable_pay` |
  | 200 | HTML | 59635 | `https://microapp.bytedance.com/app_pay/enable_pay_info` |
  | 200 | HTML | 49726 | `https://microapp.bytedance.com/app_pay/get_new_pay_status` |
  | 200 | HTML | 59436 | `https://microapp.bytedance.com/applist` |
  | 200 | HTML | 49726 | `https://microapp.bytedance.com/apply_capacity` |
  | 200 | HTML | 59436 | `https://microapp.bytedance.com/apply_resource` |
  | 200 | HTML | 59436 | `https://microapp.bytedance.com/apps/app/list` |
  | 200 | HTML | 49726 | `https://microapp.bytedance.com/user_info/common/v1/web_sdk_init/` |
  | 200 | HTML | 59635 | `https://microapp.bytedance.com/v1/` |
  | 200 | HTML | 49726 | `https://microapp.bytedance.com/v1/app/` |
  | 200 | HTML | 49726 | `https://microapp.bytedance.com/v1/app/apply` |
  | 200 | HTML | 59635 | `https://microapp.bytedance.com/v1/app/applyinfo` |
  | 200 | HTML | 49726 | `https://microapp.bytedance.com/v1/app/art_style` |
  | 200 | HTML | 49726 | `https://microapp.bytedance.com/v1/app/categories` |
  | 200 | HTML | 59436 | `https://microapp.bytedance.com/v1/app/followMicroAppOps` |
  | 200 | HTML | 49726 | `https://microapp.bytedance.com/v1/app/new` |
  | 200 | HTML | 49726 | `https://microapp.bytedance.com/v1/complaint/appeal` |
  | 200 | HTML | 49726 | `https://microapp.bytedance.com/v1/complaint/complaint` |
  | 200 | HTML | 49726 | `https://microapp.bytedance.com/v1/complaint/uploadpicture` |
  | 200 | HTML | 49726 | `https://microapp.bytedance.com/v1/feedback/` |
  | 200 | HTML | 59635 | `https://microapp.bytedance.com/v1/list` |
  | 200 | HTML | 49726 | `https://microapp.bytedance.com/v1/list_test` |
  | 200 | HTML | 49726 | `https://microapp.bytedance.com/v1/template/` |
  | 200 | HTML | 49726 | `https://microapp.bytedance.com/v1/traffic/` |
  | 200 | HTML | 59436 | `https://microapp.bytedance.com/v1/transfer/confirm_account` |
  | 200 | HTML | 59436 | `https://microapp.bytedance.com/v1/transfer/limit_query` |
  | 200 | HTML | 59635 | `https://microapp.bytedance.com/v1/transfer/list` |
  | 200 | HTML | 49726 | `https://microapp.bytedance.com/v1/transfer/send_verify_code` |
  | 200 | HTML | 59635 | `https://microapp.bytedance.com/v1/transfer/start` |
  | 200 | HTML | 49726 | `https://microapp.bytedance.com/v1/user/game_white_list` |
  | 200 | HTML | 59635 | `https://microapp.bytedance.com/v1/user/in_uc_list` |
  | 200 | HTML | 49726 | `https://microapp.bytedance.com/v1/user/qualification` |
  | 200 | HTML | 49726 | `https://microapp.bytedance.com/v1/user/ssid` |
  | 200 | HTML | 49726 | `https://microapp.bytedance.com/v1/user/webid` |
  | 200 | HTML | 49726 | `https://microapp.bytedance.com/v2/` |
  | 200 | HTML | 49726 | `https://microapp.bytedance.com/v2/app/` |
  | 200 | HTML | 59436 | `https://microapp.bytedance.com/v2/app/game_category` |

  **无鉴权 JSON 响应：0 个**

## https://ngcc.bytedance.com
- 首页：HTTP 200，长度 1540，Server=Tengine，标题=全媒体智能通信
- JS 资源：1 个
  - `https://lf-cdn.ocic-static.com/obj/ocic-fe-cdn/cg/fe/sandwich/pages/login/main.53bf3735.js`
- API 路径：0 个
- 关联域名：`a`, `bugs.chromium.org`, `bugs.webkit.org`, `bugzilla.mozilla.org`, `code.google.com`, `developer.mozilla.org`, `github.com`, `html.spec.whatwg.org`, `lf-cdn.ocic-static.com`, `olympus.bytedance.net`, `pastebin.com`, `people.mozilla.org`, `reactjs.org`, `stackoverflow.com`, `tc39.es`, `tc39.github.io`, `tools.ietf.org`, `unicode-org.github.io`, `unicode.org`, `url.spec.whatwg.org`
- 敏感字面量线索：
  - Token = `string..._1`
  - Password = `confir...on`
  - password = `access...or`

## https://scholarship.bytedance.com
- 首页：HTTP 200，长度 7862，Server=volc-dcdn，标题=
- JS 资源：5 个
  - `https://lf-flow-web-cdn.doubao.com/obj/flow-doubao/deploy/liubobo/seed_scholarship/305708/static/js/822.6864e3f3.js`
  - `https://lf-flow-web-cdn.doubao.com/obj/flow-doubao/deploy/liubobo/seed_scholarship/305708/static/js/lib-polyfill.bfa4641d.js`
  - `https://lf-flow-web-cdn.doubao.com/obj/flow-doubao/deploy/liubobo/seed_scholarship/305708/static/js/lib-react.854c36d9.js`
  - `https://lf-flow-web-cdn.doubao.com/obj/flow-doubao/deploy/liubobo/seed_scholarship/305708/static/js/lib-router.f8aa29ee.js`
  - `https://lf-flow-web-cdn.doubao.com/obj/flow-doubao/deploy/liubobo/seed_scholarship/305708/static/js/main.017e6d2a.js`
- API 路径：0 个
- 关联域名：`a`, `bytedance.larkoffice.com`, `fb.me`, `github.com`, `isgakcp4jh00.sg.larksuite.com`, `jobs.bytedance.com`, `joinbytedance.com`, `lf3-short.ibytedapm.com`, `reactjs.org`, `seed.bytedance.com`, `www.bytedance.com`, `www.w3.org`

## https://zd.feishu.bytedance.com
- 首页：HTTP 200，长度 16110，Server=Tengine，标题=飞书云空间用户诊断工具
- JS 资源：2 个
  - `https://zd.feishu.bytedance.com/static/js/html2canvas.min.js`
  - `https://zd.feishu.bytedance.com/static/js/jquery-3.6.0.min.js`
- API 路径：0 个
- 关联域名：`www.apache.org`, `www.w3.org`
