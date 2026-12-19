# Leon Fitness 微信小程序

这是原生微信小程序。用微信开发者工具选择「导入项目」，项目目录选择本目录；项目初始配置为测试号 `touristappid`。预览或正式发布时，根据开发者工具提示使用测试号或替换成自己的小程序 AppID。

小程序随包包含网站内容快照和首页图片，照片集和视频通过外部 HTTPS 地址访问。小程序启动时会请求网站发布的内容数据，成功时使用最新内容，失败时回退到随包快照。

## 内容维护

网站源码 `app/` 是内容源。网站构建脚本 `scripts/build-dist.sh` 会从构建后的页面生成 `dist/miniprogram-data/content-v1.json`，随网站一起发布。此后同一小程序的数据可以随网站更新，不必每次重新发布小程序。需要保持数据结构兼容；页面逻辑和随包图片更改仍需重新发布小程序。

需要更新小程序随包快照或首页图片时，先在仓库根目录运行：

```bash
bash scripts/build-dist.sh
python3 scripts/generate-miniprogram-content.py --dist dist --bundle miniprogram/data/content.js
```

然后在开发者工具中重新编译。原网站的历史 Flash 视频小程序无法直接播放；当前列表使用网站现有的 MP4 视频。

## 网络配置

正式使用前，在微信公众平台的小程序开发设置中按微信当前要求配置合法域名：数据请求使用 `https://www.shanghai-personaltraining.com`，视频使用 `https://static.shanghai-personaltraining.com`；相册图片也使用网站域名。具体域名类别以开发者平台及组件要求为准。开发者工具里可临时关闭合法域名校验用于本地调试；正式版仍需正确配置。

在网站更新并部署本次新增的数据文件之前，实时内容接口尚不存在，小程序会使用随包快照。网络图片和视频仍需要网络及相应域名配置。
