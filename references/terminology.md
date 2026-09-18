# NNwork 与钉钉技术术语边界

## 品牌关系

- 员工可见中文品牌：`新网办公`
- 英文品牌：`NNwork`
- 底层技术平台：钉钉开放平台（DingTalk Open Platform）

用户界面表达品牌，代码和运维契约表达真实技术平台。不要为了统一页面文案而破坏底层兼容性。

## 默认处理

| 场景 | 处理方式 | 示例 |
| --- | --- | --- |
| 页面标题、按钮、说明、占位符、确认框 | 改为“新网办公” | `钉钉登录` → `新网办公登录` |
| 页面中的身份标签 | 改品牌前缀，保留字段名 | `钉钉 userId` → `新网办公 userId` |
| 无障碍文本和图片替代文本 | 按用户可见文案处理 | `钉钉 AI 助理入口` → `新网办公 AI 助理入口` |
| API、SDK、协议、路由 | 保持原名 | `api.dingtalk.com`、`dingtalk://`、`/auth/dingtalk/` |
| provider、枚举、数据库值 | 保持原值 | `provider: "dingtalk"` |
| 函数、类、环境变量 | 保持原名 | `isDingTalkEnvironment`、`DINGTALK_*` |
| 官方截图和技术资源文件名 | 保持原名 | `dingtalk-assistant-integration.png` |
| 历史任务、事故记录和审计证据 | 默认不改 | 保留发生时的原始术语 |

## 推荐注释

在鉴权、provider、客户端跳转或开放平台接口等边界写一次清晰说明即可，不要在每个字符串旁重复：

```text
品牌约定：员工界面统一显示“新网办公（NNwork）”；底层仍使用钉钉开放平台，
因此 DingTalk SDK、路由、provider、UserID/unionId 与协议标识必须保持原名。
```

## 审计判断

- `likely-user-copy`：大概率是需要替换的前端文案。
- `technical-review`：同一行含技术术语，需判断它是 UI 标签还是不可变契约。
- `explanatory-comment`：同时说明“新网办公/NNwork”和钉钉技术关系的注释，可保留。
- `comment-review`：只提到旧品牌、没有说明映射关系的注释，建议补充或改写。

验收时，前端中的旧中文品牌应只存在于解释性注释中；英文 `DingTalk/dingtalk` 可以继续存在于技术标识、URL、协议和资源名中。
