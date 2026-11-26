
- [`src/MTCSC/util/StockTimestampEditor.java`](/home/donghao/workspace/mtcsc/MTCSC/src/MTCSC/util/StockTimestampEditor.java:1)

现在它的行为是：

- 读取原始 `stock` 数据
- 对每个原时间戳加一个随机偏移量
- 偏移量只会向后平移，也就是 `shift >= 0`
- 支持 `gaussian`、`uniform`、`poisson`
- 为了不破坏仓库里很多按时间顺序扫描的算法，我额外保证了最终时间戳严格递增，逻辑在 [`src/MTCSC/util/StockTimestampEditor.java:127`](/home/donghao/workspace/mtcsc/MTCSC/src/MTCSC/util/StockTimestampEditor.java:127)

**参数格式**

高斯分布：

```bash
java -cp out MTCSC.util.StockTimestampEditor <inputFile> <outputFile> gaussian <mean> <stddev> [seed]
```

均匀分布：

```bash
java -cp out MTCSC.util.StockTimestampEditor <inputFile> <outputFile> uniform <min> <max> [seed]
```

泊松分布：

```bash
java -cp out MTCSC.util.StockTimestampEditor <inputFile> <outputFile> poisson <lambda> [seed]
```

**例子**

```bash
javac -cp src -d out src/MTCSC/util/StockTimestampEditor.java
```

```bash
java -cp out MTCSC.util.StockTimestampEditor \
  data/STOCK/stock12k.data \
  data/STOCK/stock12k_gaussian.data \
  gaussian 5 2 42
```

```bash
java -cp out MTCSC.util.StockTimestampEditor \
  data/STOCK/stock12k.data \
  data/STOCK/stock12k_uniform.data \
  uniform 0 10 42
```

```bash
java -cp out MTCSC.util.StockTimestampEditor \
  data/STOCK/stock12k.data \
  data/STOCK/stock12k_poisson.data \
  poisson 3.0 42
```

**实现位置**

- 分布解析入口：[`src/MTCSC/util/StockTimestampEditor.java:28`](/home/donghao/workspace/mtcsc/MTCSC/src/MTCSC/util/StockTimestampEditor.java:28)
- 高斯偏移：[`src/MTCSC/util/StockTimestampEditor.java:91`](/home/donghao/workspace/mtcsc/MTCSC/src/MTCSC/util/StockTimestampEditor.java:91)
- 均匀偏移：[`src/MTCSC/util/StockTimestampEditor.java:102`](/home/donghao/workspace/mtcsc/MTCSC/src/MTCSC/util/StockTimestampEditor.java:102)
- 泊松偏移：[`src/MTCSC/util/StockTimestampEditor.java:117`](/home/donghao/workspace/mtcsc/MTCSC/src/MTCSC/util/StockTimestampEditor.java:117)

**已验证**

我已经本地编译并跑过三种分布，能生成新文件。

有一个需要你确认的点：
现在我默认“随机后移后仍保持严格递增”。如果你其实就是想要“完全独立随机平移”，哪怕会出现时间戳乱序，我也可以再给你改成不做这个递增修正。  
因为对这个项目来说，乱序时间戳大概率会让后续算法行为异常。  

如果你要，我下一步可以做两个版本中的一个：

1. 保持现在这样：随机平移 + 强制递增  
2. 改成纯随机平移：不保证递增、不保证唯一