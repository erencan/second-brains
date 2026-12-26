# second-brains

**安装达尔文的第二大脑。或者卢曼的，或者达·芬奇的。每个只需一个文件。**

[English](README.md) · [Türkçe](README.tr.md)

![同样的五条笔记放进十二种系统，其中一条标为红色](assets/overview.svg)

早在应用出现之前，人们就有了成熟的笔记方法。这里的每个“大脑”都是一个简短的文件，教你的 AI 助手使用其中一种方法。把它放进文件夹，助手就会按这种方法归档、链接和回顾你的笔记。

笔记始终是你硬盘上的纯 Markdown 文件。Claude Code、Codex、Cursor，以及任何能读写文件的助手都可以使用，也可以用 Obsidian 或其他编辑器打开。

## 开始

```sh
git clone https://github.com/erencan/second-brains
cd second-brains
python3 brain.py install darwin ~/notes
```

在 `~/notes` 中打开你的助手，然后说：*"Set up my second brain."* 规则文件是英文的，但你可以用中文交流和记笔记。

没有 Python？把一个 [`BRAIN.md`](brains/darwin/BRAIN.md) 复制到你的文件夹，让助手照着做即可。

## 选哪一个？

<table>
<tr>
<td width="33%" valign="top"><a href="brains/luhmann"><img src="brains/luhmann/card.svg" alt="Luhmann"><br><b>Luhmann</b></a><br>思路需要长期延展</td>
<td width="33%" valign="top"><a href="brains/darwin"><img src="brains/darwin/card.svg" alt="Darwin"><br><b>Darwin</b></a><br>用证据逐步论证</td>
<td width="33%" valign="top"><a href="brains/da-vinci"><img src="brains/da-vinci/card.svg" alt="Da Vinci"><br><b>Da Vinci</b></a><br>兴趣广泛，不想先分类</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="brains/locke"><img src="brains/locke/card.svg" alt="Locke"><br><b>Locke</b></a><br>收集引文与摘录</td>
<td width="33%" valign="top"><a href="brains/franklin"><img src="brains/franklin/card.svg" alt="Franklin"><br><b>Franklin</b></a><br>想改变习惯</td>
<td width="33%" valign="top"><a href="brains/aurelius"><img src="brains/aurelius/card.svg" alt="Marcus Aurelius"><br><b>Marcus Aurelius</b></a><br>想要让自己沉静的日记</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="brains/llm-wiki"><img src="brains/llm-wiki/card.svg" alt="Karpathy's LLM Wiki"><br><b>Karpathy's LLM Wiki</b></a><br>让 AI 负责全部整理</td>
<td width="33%" valign="top"><a href="brains/para"><img src="brains/para/card.svg" alt="PARA"><br><b>PARA</b></a><br>今晚就想理清文件</td>
<td width="33%" valign="top"><a href="brains/gtd"><img src="brains/gtd/card.svg" alt="GTD"><br><b>GTD</b></a><br>待办事项太多</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="brains/evergreen"><img src="brains/evergreen/card.svg" alt="Evergreen notes"><br><b>Evergreen notes</b></a><br>喜欢反复打磨想法</td>
<td width="33%" valign="top"><a href="brains/johnny-decimal"><img src="brains/johnny-decimal/card.svg" alt="Johnny.Decimal"><br><b>Johnny.Decimal</b></a><br>需要与他人共享文件</td>
<td width="33%" valign="top"><a href="brains/cornell"><img src="brains/cornell/card.svg" alt="Cornell"><br><b>Cornell</b></a><br>要准备考试</td>
</tr>
</table>

每个文件夹都用对应的方法整理了[同样的五条笔记](inputs.md)，方便先比较再选择。

## 让它活下去

第二大脑很少突然坏掉，通常是悄悄停下。有人发现自己的 AI 维基在 [1,189 份记录中只整理了 88 份](https://cyrilsimonnet.substack.com/p/my-ai-second-brain-stopped-learning)，而这时它已经停了四个月，回答问题却依然不错。

```sh
python3 brain.py doctor ~/notes
python3 brain.py doctor ~/notes --card health.svg
```

![健康卡示例](assets/health.svg)

这张卡是我们的达尔文示例闲置九个月后的样子。

检查内容包括：滞留在收件箱的笔记、没有链接的笔记、失效链接、久未回顾的笔记、缺少来源的笔记，以及助手标记的矛盾。它自己无法发现矛盾。它在本机运行，只读取笔记；卡片上只有数字，没有标题。

## 史实与改编

达尔文没有收件箱文件夹。每个大脑的页面都把“来源的记载”和“我们为助手所做的改编”分开，并附上链接。

对于在世的作者，我们只用自己的话介绍其公开发表的方法。他们均未审阅或认可本项目。

## 注意

- `install` 不会覆盖任何文件。
- 助手读取的内容会发送给模型提供商。请不要把私密笔记放进该文件夹，或改用本地模型。
- 让助手编辑之前，请先备份文件夹或使用 Git。

## 添加你的方法

缺少哪种方法？请看[贡献指南](CONTRIBUTING.md)（英文）。

[MIT](LICENSE)
