# MIUI Auto Tasks

小米社区自动签到及每日任务脚本，支持多账号、人机验证自动解决、多渠道消息推送。

## 功能

- 每日签到（社区成长值）
- 浏览帖子超过10秒
- 浏览个人主页10秒
- 浏览指定专题页
- 浏览视频帖子超过5分钟
- 点赞他人帖子
- 加入/退出小米圈子
- 参与拔萝卜获得奖励
- 微信小程序签到获额外成长值

## 环境要求

- Python 3.10+

## 安装

```bash
pip install -r requirements.txt
```

## 配置

编辑 `data/config.yaml` 文件。

注意：仓库中不要保留真实账号、真实 Cookie、真实 API Key、真实推送 Token。下面示例全部使用占位符。

```yaml
preference:
    geetest_url: ''
    geetest_params: {}
    geetest_data: {}
    api_key: 'YOUR_2CAPTCHA_API_KEY'  # 2Captcha API Key（用于自动过人机验证）

accounts:
-   uid: '你的UID'
    password: '你的密码或32位MD5'
    cookies:
        deviceId: wb_xxxxxxxxxxxx
        pass_ua: web
        uLocale: zh_CN
        passInfo: login-end
        cUserId: your_cUserId
        miui_vip_serviceToken: your_miui_vip_serviceToken
        miui_vip_slh: your_miui_vip_slh
        miui_vip_ph: your_miui_vip_ph
    login_user_agent: 'Mozilla/5.0 ...' # 尽量和真实浏览器保持一致
    user_agent: 'Mozilla/5.0 ...' # 尽量和真实浏览器保持一致
    device: ''
    device_model: ''
    CheckIn: true        # 每日签到
    BrowseUserPage: true # 浏览个人主页
    BrowsePost: true     # 浏览帖子
    BrowseVideoPost: true # 浏览视频
    ThumbUp: true        # 点赞帖子
    BrowseSpecialPage: true # 浏览专题页
    BoardFollow: true    # 加入圈子
    CarrotPull: true     # 拔萝卜
    WxSign: true         # 微信签到

ONEPUSH:
    notifier: ''  # 推送方式
    params:
        title: 小米社区签到
        markdown: false
        token: 'YOUR_PUSH_TOKEN'
        userid: 'YOUR_PUSH_USERID'
```

### 任务开关说明

在每个账号下，将对应任务设为 `true` 启用，`false` 禁用。

### 人机验证

脚本在签到时可能触发极验人机验证，需要配置 [2Captcha](https://2captcha.com/) 的 API Key 来自动解决。在 `preference.api_key` 中填入你的 key。

## 新账号接入建议

陌生账号不要只靠“账号 + 密码”硬登。第一次成功登录，通常依赖浏览器真实环境尽量对齐，重点是：

- `User-Agent`
- `deviceId`
- `pass_ua`
- `uLocale`

### 推荐流程

1. 先在本机浏览器打开小米相关页面，并开启抓包工具。
2. 先退出当前小米账号登录状态。
3. 再重新手动登录这个小米账号一次。
4. 抓包时重点盯住这两个域名：
   - `account.xiaomi.com`
   - `api.vip.miui.com`
5. 在“退出后重新登录”的整个过程中，记录这些值：
   - `User-Agent`
   - `deviceId`
   - `pass_ua`
   - `uLocale`
   - 可选：`passInfo`、`cUserId`、`miui_vip_serviceToken`、`miui_vip_slh`、`miui_vip_ph`
6. 先按上面的配置模板填写账号。
   - 这里不要急着填一大堆 Cookie，先把最关键的浏览器环境字段填进去。
   - 陌生账号第一次本地跑通后，脚本通常会自动补出更多字段。
7. 优先在本机运行脚本，不要先在服务器首登。
8. 如果本机成功登录，让脚本自动补全剩余 Cookie。
9. 本机跑通后，再把最终成功的 `data/config.yaml` 复制到服务器。
   - 这一步很重要，服务器尽量直接使用“本机成功后产出的成品配置”。

### 两个关键域名各看什么

1. `account.xiaomi.com`

主要看登录环境相关内容，例如：

- `deviceId`
- `pass_ua`
- `uLocale`
- `passInfo`
- 有时还能看到 `passToken`、`cUserId`、`userId`

说明：
这部分更偏“登录环境”，决定脚本第一次登录时像不像你真实浏览器。

2. `api.vip.miui.com`

主要看社区登录态相关内容，例如：

- `miui_vip_serviceToken`
- `cUserId`
- `miui_vip_slh`
- `miui_vip_ph`

说明：
这部分更偏“社区侧 Cookie”，决定脚本后续访问社区任务接口时是否有效。

### 本机成功后理想上会自动补出的字段

如果第一次本机登录成功，脚本后续通常会自动补出：

- `passToken`
- `userId`
- `passport_slh`
- `passport_ph`
- `serviceToken`
- `miui_vip_a_serviceToken`
- `miui_vip_a_slh`
- `miui_vip_a_ph`

说明：
这些字段不用一开始强行手填，很多时候本机首次登录成功后会自动写回配置。

### 常见问题

1. 弹短信验证或扫码验证

原因：
当前环境被小米判成高风险登录。

处理：
优先在本机先成功一次，再把成功后的 `config.yaml` 复制到服务器。

2. 本机能跑，服务器不行

原因：
服务器 IP 和本机环境不同，可能继续触发风控。

处理：
让本机先补齐 Cookie，再把最终配置覆盖到服务器。

3. 二维码生成时报 PIL 缺失

原因：
`Pillow` 装到了错误的 Python 版本里。

处理：
把 `Pillow` 安装到脚本实际运行的那个 Python 解释器里。

## 消息推送

支持以下推送渠道（在 `notify.py` 中通过环境变量或直接修改 `push_config` 配置）：

| 渠道 | 配置项 |
|------|--------|
| Bark | `BARK_PUSH` |
| 钉钉机器人 | `DD_BOT_TOKEN` + `DD_BOT_SECRET` |
| 飞书机器人 | `FSKEY` |
| Telegram | `TG_BOT_TOKEN` + `TG_USER_ID` |
| 企业微信应用 | `QYWX_AM` |
| 企业微信机器人 | `QYWX_KEY` |
| Server酱 | `PUSH_KEY` |
| Push+ | `PUSH_PLUS_TOKEN` |
| go-cqhttp | `GOBOT_URL` + `GOBOT_QQ` |
| Gotify | `GOTIFY_URL` + `GOTIFY_TOKEN` |
| PushDeer | `DEER_KEY` |
| PushMe | `PUSHME_KEY` |
| SMTP邮件 | `SMTP_SERVER` + `SMTP_EMAIL` + `SMTP_PASSWORD` |
| Ntfy | `NTFY_URL` + `NTFY_TOPIC` |
| 自定义Webhook | `WEBHOOK_URL` + `WEBHOOK_METHOD` |

## 运行

```bash
python miuitask.py
```

## 注意事项

- 启用功能意味着你愿意自行承担相关风险
- 建议使用代理时确保代理稳定，否则 2Captcha 请求可能失败
- 如不需要代理，运行前清除代理环境变量：
  ```bash
  # Windows PowerShell
  $env:HTTP_PROXY = ""
  $env:HTTPS_PROXY = ""
  ```

## 致谢

基于以下项目修改整理：

- [miui-auto-tasks](https://github.com/0-8-4/miui-auto-tasks)
- [By-MIUI-Auto-Tasks-2026](https://github.com/a312354805/By-MIUI-Auto-Tasks-2026)
