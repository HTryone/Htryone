# Hello Wujie 品牌资源包（Brand Kit）v2

> 品牌名：**无界云**｜Logo 文字标：无界云（微软雅黑 Bold）｜标语：Hello 无界｜所有标志母版集中在 `Templates/`（每个标志一个母版文件，每次跑脚本自动同步）
> 场景：**网站为主**（无手机端规格）｜生成日期：2026-09-21（v2）

**v2 变更**：① 白色 Logo 全部自带深色底（`-ondark`），不再有"打开一片空白"的 SVG ② Logo 提供方形 + 长方形两种 ③ PNG/ 高清母版改为白底为主、透明底成对提供 ④ 移除 iOS/Android 手机端规格

## 命名规则（先看这个）

| 后缀 | 含义 |
|------|------|
| 无后缀 | 透明背景 |
| `-whitebg` | 白色背景（不透明） |
| `-ondark` | 自带深色底 `#0B1220` 的完整成品（可直接预览、直接用） |
| `-white` | 白形透明底（放深色 UI 上用；在白底查看器里看着"空白"属正常） |
| `-transparent` | 透明背景（与 `-whitebg` 成对出现时） |

## 目录结构与文件用途

### Logo/ — 主 Logo（方形 + 长方形，日常首选）
| 文件 | 背景 | 用途 |
|------|------|------|
| `logo-square.svg` / `.png` | 透明 | **方形**纯图形 Logo，通用 |
| `logo-square-whitebg.png` | 白色 | 方形白底版 |
| `logo-horizontal.svg` / `.png` | 透明 | **长方形**横版组合（图形 + 「无界云」），网页顶栏、页眉 |
| `logo-horizontal-whitebg.png` | 白色 | 横版白底版 |
| `logo-stacked.svg` / `.png` | 透明 | 竖版组合（图形上、文字下） |
| `logo-stacked-whitebg.png` | 白色 | 竖版白底版 |
| `logo-horizontal-ondark.svg` / `.png` | 深色 | 深色页面顶栏用（自带深底，直接可看） |
| `logo-square-ondark.svg` / `.png` | 深色 | 方形深底版（深色卡片、页脚） |
| `logo-stacked-ondark.svg` / `.png` | 深色 | 竖版深底版 |

### Icon/ — 网站内嵌图标（全部透明底方形）
| 文件 | 用途 |
|------|------|
| `icon.svg` | 矢量母版，任意缩放（墨黑，浅色 UI 用） |
| `icon-16/24/32/48/64/128/256/512.png` | 按像素命名，UI 按钮、导航、列表图标 |
| `icon-white.svg` + `icon-white-*.png` | **白色**图标（透明底），深色 UI 用 |
| `icon-ondark.svg` | 深底白标预览版（想直观看效果就开这个） |

### App-Icon/ — 桌面端 / PWA 应用图标（精简版，无手机规格）
| 文件 | 用途 |
|------|------|
| `app-icon.ico` | Windows 桌面图标（256/128/64/48/32/16 六档合一） |
| `app-icon-512.png` | PWA manifest 大图标 |
| `app-icon-256.png` | 通用中尺寸 |
| `app-icon-192.png` | PWA manifest 标准尺寸 |
| `app-icon-white-512.png` | 白形透明底（深色启动页/深色安装界面用） |
| `app-icon-ondark-512.png` | 自带深底版（可直接预览） |

### Favicon/ — 网站收藏夹图标（放网站根目录）
| 文件 | 用途 |
|------|------|
| `favicon.ico` | 浏览器首选，48/32/16 三档合一 |
| `favicon-16.png` / `favicon-32.png` / `favicon-48.png` | `<link rel="icon">` 按需引用 |
| `favicon-white-16.png` / `favicon-white-32.png` | 白形透明底，深色主题站点配 `media="(prefers-color-scheme: dark)"` 用 |

### Social/ — 网页分享卡片与社交图（自带背景成品）
| 文件 | 用途 |
|------|------|
| `og-image-1200x630.png` | Open Graph 分享卡（官网口径「Hello 无界」） |
| `twitter-card-1200x675.png` | X / Twitter 卡片（16:9） |
| `x-header-1500x500.png` | X（Twitter）主页横幅 |
| `avatar-400x400.png` | 方形头像（品牌蓝底白标） |

### Monochrome/ — 单色版（印刷、刻印、水印）
| 文件 | 背景 | 用途 |
|------|------|------|
| `mark-black.svg` / `.png` | 透明 | 纯黑图形 |
| `lockup-black.svg` / `.png` | 透明 | 纯黑横版组合 |
| `mark-white-ondark.svg` / `.png` | 深色 | 纯白图形（自带深底，可正常预览） |
| `lockup-white-ondark.svg` / `.png` | 深色 | 纯白横版组合（自带深底） |

### SVG/ — 矢量母版库（改稿源头）
| 文件 | 说明 |
|------|------|
| `wujie-mark.svg` | 原始比例图形（墨黑，图形居中） |
| `wujie-mark-color.svg` | 原始比例图形（品牌蓝，图形居中） |
| `wujie-icon-square.svg` | 方形留白图形（墨黑） |
| `wujie-icon-square-color.svg` | 方形留白图形（品牌蓝） |
| `wujie-lockup-horizontal.svg` | 横版组合（透明） |
| `wujie-lockup-stacked.svg` | 竖版组合（透明） |
| `wujie-lockup-horizontal-ondark.svg` | 横版白色（自带深底） |

### PNG/ — 高清母版（白底为主，透明成对提供）
| 文件 | 说明 |
|------|------|
| `logo-square-2048-whitebg.png` / `-transparent.png` | 方形 2048px |
| `logo-horizontal-3200-whitebg.png` / `-transparent.png` | 横版 3200px |
| `logo-stacked-2400-whitebg.png` / `-transparent.png` | 竖版 2400px |
| `mark-2048-whitebg.png` / `-transparent.png` | 原始比例图形 2048px（图形居中，四周留白 12%） |

### JPG/ — 不透明 JPG 成品（体积小，聊天工具/文档/不支持透明的场景用）
| 文件 | 说明 |
|------|------|
| `logo-square-1024.jpg` / `logo-horizontal-2000.jpg` / `logo-stacked-1200.jpg` | 三种 Logo 白底 JPG |
| `mark-2048.jpg` / `mark-black-1024.jpg` | 图形白底高清 / 纯黑单色 |
| `lockup-black-1600.jpg` | 黑色横版白底 |
| `logo-square-ondark-1024.jpg` | 方形深底白标 JPG（深色文档/深色聊天主题用） |
| `mark-white-ondark-1024.jpg` | 原始比例白标深底 JPG |
| `og-image-1200x630.jpg` / `twitter-card-1200x675.jpg` / `x-header-1500x500.jpg` / `avatar-400x400.jpg` | 社交成品图 JPG 版（深底/蓝底，与 Social/ 同布局） |

> JPG 无透明通道，故没有白色单色版（白形会不可见）和透明底版；需要透明用 `PNG/` 或 `SVG/`。

### Templates/ — 标志母版库（每个标志一个母版，二次设计从这里拿）
| 文件 | 说明 |
|------|------|
| `00-原始模板-勿编辑.svg` | Gemini 原始母版副本（脚本图形来源，勿编辑） |
| `01-wujie-mark-optimized.svg` | 图形居中优化版（对外发素材用这个） |
| `02-wujie-mark-color.svg` | 图形居中优化版（品牌蓝） |
| `03-icon-square.svg` / `04-icon-square-color.svg` | 方形图标母版（墨黑 / 品牌蓝） |
| `05-lockup-horizontal.svg` | 横版锁排母版（无界云） |
| `06-lockup-horizontal-ondark.svg` | 横版锁排母版（白字深底） |
| `07-lockup-stacked.svg` | 竖版锁排母版（无界云） |
| `08-social-og-master.svg` | 社交分享卡母版（1200×630，Hello 无界） |

### Brand-Guidelines/
| 文件 | 用途 |
|------|------|
| `brand-guidelines.md` | 品牌规范：颜色、字体、留白、最小尺寸、禁用示例 |

### Scripts/ — 生成脚本（改资源只改这里，不手改图片）
| 文件 | 用途 |
|------|------|
| `build_brand.py` | 一键重生成全套资源的脚本（参数区可改文字/字号/颜色/间距） |
| `requirements.txt` | Python 依赖清单（resvg-py、pillow） |
| `维护指南.md` | **改稿必读**：环境准备、常见修改对照表、换母版流程、常见问题 |

## 快速取用（网站场景）

- **网页顶栏** → `Logo/logo-horizontal.svg`（深色页面用 `logo-horizontal-ondark.svg`）
- **网站图标** → `Favicon/` 三件套
- **页面内图标/按钮** → `Icon/`
- **分享到微信/X** → `Social/og-image-1200x630.png`
- **打印 / 白底文档** → `PNG/*-whitebg.png`（要小体积用 `JPG/`）
- **深色页面的图标** → `Icon/icon-white-*.png`（透明白标）
- **想改文字/颜色/尺寸** → `Scripts/维护指南.md`

## 颜色速查

| 名称 | 色值 | 用途 |
|------|------|------|
| 墨黑 Ink | `#111111` | 默认 Logo 色（浅色背景） |
| 品牌蓝 Primary | `#2563EB` | 强调色、彩色头像底 |
| 深空蓝 Dark | `#0B1220` | 深色背景 / 社交卡片底 |
| 纯白 White | `#FFFFFF` | 深色背景上的 Logo / 文字 |
