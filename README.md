# HKU 3D Map — Main Campus

香港大学本部的可编辑 3D 资产，供 Blender 创作、网页展示及社区继续补建。模型覆盖校园总览、主校园航拍场景和大学街；不包含原始参考照片、宣传视频、旧版审片工程或离线打包 HTML。

## 快速开始

1. 安装 Blender 5.3 或更高版本。模型贴图已经打包在 `.blend` 中。
2. 下载本仓库并确认 Git LFS 资产已取回：

   ```sh
   git lfs install
   git clone https://github.com/knowzou/HKU-3D-MAP-MainCampus.git
   cd HKU-3D-MAP-MainCampus
   git lfs pull
   ```

3. 在 Blender 中打开 `blender/scenes/` 下的场景：

   - `campus-overview.blend`：轻量总览底模，适合快速定位和脚本试验。
   - `hku-main-campus.blend`：高细节校园主场景，含相机动画。
   - `university-street.blend`：大学街上下层场景，含扶梯和相机动画。

   `.glb` 可在 Blender、网页或其他支持 glTF 的软件中导入。模型坐标和楼宇编号见 `metadata/`。

## 用 Blender 输出视频

打开场景后，在 **Output Properties** 检查分辨率、帧率和输出目录，再用 **Render → Render Animation** 输出。也可以在终端运行：

```sh
blender -b blender/scenes/hku-main-campus.blend -a
```

输出位置、编码器、分辨率与帧范围由场景中的输出设置决定。若要编码为 MP4，可使用 FFmpeg；请先确认本机已安装。不同 Blender、显卡和渲染设备的结果会有差异。项目提供可编辑场景和镜头动画，不承诺逐像素或字节级复现历史成片。

## 用 GPT 继续建模或做网页

把所需 `.blend` 或 `.glb` 提供给具有本地文件访问和代码执行能力的 GPT，并要求它先读取 `metadata/buildings.csv`、`metadata/anchors.json` 和 `metadata/coordinate-system.md`。建议先复制一份场景再修改，保留原始文件。

可直接使用的提示词：

> 请先检查这个 Blender 场景的对象、材质、坐标和相机。根据我提供的、允许用于本项目的参考照片，只修改地图编号为 31 的大学街附近建筑。先另存为新文件，再写 Blender Python 脚本完成修改，并输出一张预览图。不要改动其他楼宇或覆盖原文件；把使用的参考来源记录到新的 provenance 文件中。

制作网页时，可将 `models/glb/` 中的 GLB 交给 GPT，让它生成 Three.js、Babylon.js 等查看器。Blender 用来建模和导出 GLB；HTML 查看器由网页代码加载 GLB。仓库的 `viewer/index.html` 提供一个可直接运行的基础查看器。要在本地查看网页，可在仓库根目录运行：

```sh
python3 -m http.server 8000
```

随后浏览器访问 `http://localhost:8000/viewer/`。网页需要联网加载 Three.js；若要离线运行，需要下载并随项目提供对应网页依赖。

## 项目内容

- `blender/scenes/`：三份可编辑 Blender 场景。
- `models/glb/`：轻量底模、完整校园和大学街的 GLB 交换模型。
- `metadata/`：楼宇编号、地理坐标、锚点和来源说明。
- `references/sources.csv`：逐项参考照片的来源与许可元数据；**没有照片文件**。
- `previews/`：大学街交互场景预览图。
- `releases/SHA256SUMS.txt`：发布资产校验值。
- `LICENSE-CODE.txt`、`LICENSE-MODEL.md`、`NOTICE.md` 和 `ASSET-LICENSES.csv`：代码、模型及上游来源说明。

大模型使用 Git LFS。首版现有资产约 818 MiB；补齐大学街 GLB 后约 1.16 GiB，具体以仓库当前版本和 LFS 下载量为准。

## 许可与致谢

模型由原创补建几何、香港政府公开空间数据及第三方材质等共同构成。复用含 CSDI 数据的模型时，请保留 [CSDI 来源及使用条款](https://portal.csdi.gov.hk/csdi-webpage/doc/TNC) 的署名链接。请先读 `LICENSE-MODEL.md`、`NOTICE.md` 和 `ASSET-LICENSES.csv`。不能将这些文件理解为对底层地图数据或第三方组件重新授权。参考照片仅列来源，不随仓库再分发。

项目为独立社区模型，不代表香港大学或香港特区政府，也不构成测绘成果。精度、覆盖范围及已知限制见 `metadata/provenance/final-model-notes.md`。

## 参与补建

欢迎按 `CONTRIBUTING.md` 提交局部改进。请提供修改范围、来源和许可，避免上传未获再分发授权的照片、地图切片或第三方文件。
