# 工程维护

离线查看无需安装依赖。使用支持 WebGL 2 的浏览器打开 K65_Palm_P10/Palm.html，中文路径请按 UTF-8 解压。原电脑环境为 macOS、Python 3.9.6、cadquery 2.5.2、cadquery-ocp 7.7.2、ezdxf 1.4.2、numpy 2.0.2。新平台依可用的兼容包选择独立环境。这些是已记录的版本，未在目标系统安装测试。

## 修改时的顺序

在项目副本内操作。以 K65_Palm_P10 为工作目录。先读脚本，再按需执行。只接续聊天或看模型不必运行以下步骤。

1. palm.py 从 R4_reference.step 和参数生成 STEP、BOM 与分件 DXF，并检查干涉。check.py、verify.py 核对挂钩运动和两处六角螺母。output.py 写 GLB。
2. order.py 输出名义尺寸的 Order/*.dxf。compensate.py 读取名义图，生成 Cut_005/*.dxf。verify005.py 复核。切勿把上机文件当成名义图再次处理。
3. finish.py 将 GLB 嵌入 viewer.template，读取 FactoryNotes 中保存的最新工厂说明与采购表，复制沉孔参考。这里已把对旧版 P6、P8 文件夹的依赖替换为本地模板与文档。结构变更时手动同步这些文字、预览的零件序号和挂钩示意，不能只换 GLB。
4. annotate.py 输出工艺图和纯切割图。引线坐标、标注、零件数量和下单说明都需随设计复核。export_png.cjs 使用 Node.js、playwright 与 Chromium 导出高清图，需可用的中文字体。确认图面后用 package.py 打包最终工厂 ZIP。各脚本默认覆盖同名输出，版本号和文件名写在多处，改版时需同步更新。
5. K65_R4/Source 为两份原始下料图。K65_R4 下保留重建代码、装配对照和原图与适配版模型。除非用户修改键盘主体，手托沿用现成 R4_reference.step。

迁移包只整理了当前工程所需的脚本和历史正文。原始预览、STEP、下单 ZIP 均保留。可在迁移根目录运行 python verify_transfer.py 检查文件完整性；修改后校验值会发生变化。
