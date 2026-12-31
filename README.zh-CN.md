# LLMPDB

**用大语言模型构建超出 AlphaFold 3 输入能力的分子结构**

[English](README.md) · [中英双语交互图集](https://llm4bio.github.io/blog/llm-build-molecule-structures/) · [逐例分析](analysis/cases-ZH.md) · [全部结构](Relaxed) · [旋转视频和 GIF](https://github.com/llm4bio/LLMPDB/releases/tag/v1.0)

80 个案例覆盖 12 类分子与组装任务，包括 49 个计算模型、16 个混合或简化模型、15 个实验参照。每个案例都说明了研究背景、构建难点、得到的结构、合理性依据和剩余疑问。点击图集中的分子可切换不同构象或分片，查看旋转、坐标与论文来源。

[![80 个案例的透明背景总览，按各自尺寸取景](LLMPDB-80-ZH.png)](LLMPDB-80-ZH.png)

## 哪些问题超出了输入格式的能力？

[80 个案例的分析](analysis/cases-ZH.md)逐一说明了 AF3 的预测边界。[AlphaFold Server](https://www.ebi.ac.uk/training/online/courses/alphafold/alphafold-3-and-alphafold-server/alphafold-server-your-gateway-to-alphafold-3/) 每次最多接收 5,000 个 token，AAV2 归档衣壳仅已解析的残基就有 31,140 个。司美格鲁肽涉及另一项限制，[Server 的修饰清单](https://github.com/google-deepmind/alphafold/blob/c77e5d2a8961d1a353632c462914ff0a32a950f6/server/README.md)没有 Aib。[本地 AF3](https://github.com/google-deepmind/alphafold3/blob/b29605a1e58b4134fd1cbe410b7bc3746c69cf8a/docs/input.md#user-provided-ccd) 支持自定义化学组分，[输入规模取决于硬件](https://github.com/google-deepmind/alphafold3/blob/82deea9e84e04eec0f48c82ea18a9e02ccac29db/docs/performance.md)。本项目核对了输入要求与缺少的实验信息，尚未对预测准确率开展对照测试。

按 [AlphaFold 3 公开本地版的输入规范](https://github.com/google-deepmind/alphafold3/blob/b29605a1e58b4134fd1cbe410b7bc3746c69cf8a/docs/input.md#bonds)，可以指定配体的共价连接。9 个案例中选取的 24 条连接有 14 条属于这种情况。7 条跨越两条聚合物链，保留两条聚合物身份时，当前输入字段无法要求这些键必须形成。另外 3 条是利那洛肽的内部二硫键，可以存入同一个化学组分的连接图。项目尚未对比预测精度。[24 条连接明细](analysis/links.csv)

- [司美格鲁肽](Relaxed/02_Semaglutide)使用 X 链标记从 Lys26 补建的脂肪二酸侧臂。该姿态可供检查局部接触，构象分布仍需研究。
- [T-DM1](Relaxed/03_T-DM1)选取了四个赖氨酸，说明书给出的平均载药比 3.5 无法决定它们能否在一个分子上共存。[T-DXd](Relaxed/04_T-DXd)则选取八个半胱氨酸接点。
- [MariTide](Relaxed/01_MariTide)采用 Lys341 与代理肽展示架构。原始论文报告的 28 号偶联物使用 E384C，当前示意模型不能用于判断真实接头的原子接触。[发现论文](https://doi.org/10.1021/acs.jmedchem.6c00032)
- [Ex3](Relaxed/48_Ex3)包含六个实验复合物。在闭合、中间和开放三组中，LH 型的抗原几何中心距分别比 HL 型大 14.96、13.15 和 8.50 Å。该比较使用共同可见的 508 个 sEGFR 和 168 个 CD3 的 Cα 位点，不能直接推算膜间距与活性。[复算数据](analysis/ex3.csv)

## 文件、来源与核验

143 份 PDB 和 35 份 mmCIF 包含不同构象、参照和同坐标系分片。大型组装体跨分片分析请使用完整 mmCIF，编号 47 的两份大文件采用 gzip 压缩。每个目录中的 case.json 记录了来源与处理过程。[案例清单](Relaxed/catalog.csv) · [文献关联](analysis/literature.csv) · [参考文献](analysis/references.bib)

大语言模型辅助整理证据、编写装配脚本和定位几何异常。坐标来自实验模板、显式连接、片段重建与受限优化。安装 Gemmi、NumPy、SciPy 和 OpenMM 后，在仓库根目录运行下列脚本可复算关键成键、Ex3 距离及已发布坐标的几何筛查。

~~~sh
python3 analysis/links.py
python3 analysis/ex3.py
python3 analysis/audit.py
~~~

初始文件有 2,469 项超出阈值，另有 374 对原子需核对连接。修整后按同一组规则复查，两项计数均为零，42 个文件仍有 384 处标准蛋白坐标缺口。筛查仅覆盖单个 PDB 内的规定项目。非标准化学细节、跨分片接触、完整构象评估和密度拟合仍需专项检查。[修整前后对照](analysis/paired_audit.csv) · [逐文件核验](Relaxed/checks.csv) · [缺口清单](Relaxed/gaps.csv)

## 图片与旋转

146 个视图包含每份 PDB 和 3 个完整组装体。各目录的 media 子目录内有 2160 × 2700 透明 PNG，发布页有同名 8 秒旋转 MP4 和循环 GIF。影片是固定构象的旋转展示。纳米颗粒采用剖视，细长结构采用近轴视角。颜色用于区分组分，大型组装会重复使用颜色。[文件尺寸与 SHA-256 校验值](analysis/media.csv)

