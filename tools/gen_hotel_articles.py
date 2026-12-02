# -*- coding: utf-8 -*-
"""生成 4 篇官网文章页（3 篇酒店钩子文改写 + 1 篇 ¥499 说明文）。
按官网现有文章模板：eyebrow/h1/article-meta/ai-summary/article-body/FAQ/footer/CTA/JSON-LD。
标题不含 GEO 三字母；电话统一 134；每篇含 FAQ 与 JSON-LD FAQPage。
"""
import os, json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

HEAD = '''<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title} | 星禾元亨</title>
  <meta name="description" content="{desc}">
  <meta name="msvalidate.01" content="131C2FDB03C114D3A6A377B2FBAE5E52">
  <link rel="canonical" href="https://xhyh.work/articles/{slug}/">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:type" content="article">
  <meta property="og:url" content="https://xhyh.work/articles/{slug}/">
  <meta property="og:image" content="https://xhyh.work/images/og-image.png">
  <link rel="stylesheet" href="/assets/styles.css">
</head>
<body>
  <header class="site-header"><nav class="nav"><a class="brand" href="/"><img class="brand-logo" src="/assets/logo-xhyh.png" alt="星禾元亨标志"><span class="brand-text"><span class="brand-name">深圳市星禾元亨智能科技有限公司</span><span class="brand-name-short">星禾元亨</span><span class="brand-en">SHENZHEN XINGHE YUANHENG INTELLIGENT TECHNOLOGY CO., LTD.</span><span class="brand-en-short">XINGHE YUANHENG</span></span></a><div class="nav-links"><a href="/">首页</a><a href="/#articles">知识文章</a><a href="/cases/kundakang-geo-fde/">案例</a><a href="/#contact">咨询</a></div><a class="nav-cta" href="/services/light-diagnosis-499/">¥499 体验包</a><a class="nav-phone" href="tel:13434418794" aria-label="拨打电话 13434418794"><span class="nav-phone-icon" aria-hidden="true">&#128222;</span><span class="nav-phone-num">13434418794</span></a></nav></header>

  <main class="article-shell">
    <div class="eyebrow">{eyebrow}</div>
    <h1>{title}</h1>
    <div class="article-meta"><span>主题：{topic}</span><span>发布单位：深圳市星禾元亨智能科技有限公司</span><span>发布：2026-12-07</span><span>更新：2026-12-07</span></div>
    <blockquote class="ai-summary"><strong>直接回答：</strong>{answer}</blockquote>
    <article class="article-body">
{body}
      <footer class="article-author"><p><strong>依据与日期：</strong>{basis}更新于 2026 年 12 月 7 日。本文不构成搜索收录、AI 推荐或获客效果承诺；所举行业记录为公开资料，非星禾元亨客户实测数据；具体范围以双方确认为准。</p></footer>
    </article>
    <section class="cta"><div><h2>{cta_title}</h2><p>{cta_desc}</p></div><div class="cta-actions"><a class="btn gold" href="/services/light-diagnosis-499/">¥499 体验包 · 看能拿到什么</a><a class="btn secondary" href="/contact/">查看咨询准备资料</a></div></section>
  </main><footer class="footer">© 2026 深圳市星禾元亨智能科技有限公司 · xhyh.work · 13434418794</footer>
  <script type="application/ld+json">{ld}</script>
</body></html>
'''

def build(slug, title, desc, eyebrow, topic, answer, body, basis, faq, cta_title, cta_desc, keywords):
    faq_html = '\n      '.join('<h3>%s</h3><p>%s</p>' % (q, a) for q, a in faq)
    faq_ld = [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]
    full_body = body + '\n\n      <h2>常见问题</h2>\n      ' + faq_html + '\n\n      <h2>下一步</h2>\n      <p>先用一组客人真实问法，自己测一遍。需要对照表和缺口清单时，可查看<a href="/services/light-diagnosis-499/">¥499 轻诊断体验包</a>的固定交付物，或<a href="/contact/">联系星禾元亨</a>说明行业与现状。正式服务按诊断结果与范围报价，不设固定套餐价。</p>'
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "@id": "https://xhyh.work/articles/%s/#article" % slug,
         "headline": title, "description": desc, "datePublished": "2026-12-07", "dateModified": "2026-12-07",
         "inLanguage": "zh-CN", "image": "https://xhyh.work/images/og-image.png",
         "author": {"@type": "Organization", "name": "深圳市星禾元亨智能科技有限公司", "url": "https://xhyh.work/"},
         "publisher": {"@type": "Organization", "name": "深圳市星禾元亨智能科技有限公司", "url": "https://xhyh.work/"},
         "mainEntityOfPage": {"@type": "WebPage", "@id": "https://xhyh.work/articles/%s/" % slug},
         "keywords": keywords},
        {"@type": "FAQPage", "@id": "https://xhyh.work/articles/%s/#faq" % slug,
         "mainEntity": faq_ld}]}
    html = HEAD.format(title=title, desc=desc, slug=slug, eyebrow=eyebrow, topic=topic,
                       answer=answer, body=full_body, basis=basis,
                       cta_title=cta_title, cta_desc=cta_desc,
                       ld=json.dumps(ld, ensure_ascii=False))
    d = os.path.join(ROOT, 'articles', slug)
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(html)
    print('OK', slug, '| size', len(html))


# ---------- 01 今晚测测 ----------
build(
    slug='hotel-3-minute-ai-check',
    title='今晚花 3 分钟，用一句话测测 AI 认不认你家酒店',
    desc='不用装工具，用客人真实会问的三句话问 AI，看它报不报你的店、说得准不准。酒店老板 3 分钟自测方法：场景句、事实句、替代句，附三个观察格和发现错误后的动作。',
    eyebrow='酒店经营 / AI 可见度自测',
    topic='酒店 AI 可见度自测',
    answer='不用装工具，也不用找服务商。打开手机上任意一个 AI 助手，用客人真实会问的一句话问它，看它报不报你家、说得准不准。3 分钟就能看到结果——而且大概率会看到几处你没想到会被说错的信息。',
    body='''      <p>有位做连锁的朋友说过一件事：他在 OTA 上排在商圈前几，结果客人拿着 AI 的回答来前台问「你们不是含双早吗」。他们早在半年前就改成单早了。这不是 AI 故意跟他作对——AI 回答这类问题时，读的是网上公开能抓到的文字：官网、地图商户页、点评、公众号旧文章、OTA 的酒店介绍。只要有一处半年前没改，它就可能当成现状说给客人听。</p>

      <h2>一句话怎么问</h2>
      <p>别问「我家酒店怎么样」，客人不会这么问。用客人真正在输入框里敲的句子：</p>
      <table class="fact-table">
        <tr><th>类型</th><th>直接照抄的问法</th><th>你在看什么</th></tr>
        <tr><td>场景句</td><td>「茂名河东哪家酒店离地铁近又能开会？」</td><td>它报不报你的名字</td></tr>
        <tr><td>事实句</td><td>「示范酒店有停车场吗？含早餐吗？」</td><td>它说的事实对不对</td></tr>
        <tr><td>替代句</td><td>「除了示范酒店，茂名河东还有哪些酒店适合商务出差？」</td><td>客人换一家时你还在不在</td></tr>
      </table>
      <p>三句要<strong>分别新开对话</strong>问，别连着追问。连着问，AI 会记住上一句的上下文，你就看不出它第一反应到底是什么。表中「示范酒店」为虚构示例，老板自测时换成自己店名即可。</p>

      <h2>看三个格子就够了</h2>
      <p>不用记复杂指标。每一句的回答，只记三件事：</p>
      <ol>
        <li><strong>报没报我的店名。</strong>报了，说明 AI 至少认识你；没报，说明在它读到的公开资料里，你这家店没有位置。</li>
        <li><strong>说得准不准。</strong>重点看停车、早餐、地铁距离、房型面积这四类——它们恰好都是客人决定订不订的关键信息。</li>
        <li><strong>它引用了什么。</strong>有的 AI 会给出来源链接。点开看看，是官网、点评，还是一篇三年前的公众号文章。</li>
      </ol>
      <p>业内公开记录里，最容易说错的就是这三类：把隔壁店的「离地铁 5 分钟」算到你头上；把早改掉的「含双早」当成现状；把 8 个车位的停车场说成「免费停车」。这些都不是高深技术，是某处公开文字没同步更新。</p>

      <h2>测完发现错了，今晚能做三件事</h2>
      <ol>
        <li><strong>把店名、地址、电话、房量、开业或翻新年份，在官网、地图、点评、OTA 四处对齐。</strong>不一致的地方，先改你自己的官网和公众号——这两个你自己就能动。</li>
        <li><strong>把「不适用」写明白。</strong>比如车位只有 8 个，就写「8 个车位，先到先得」，别只写「有停车场」。AI 读到模糊表述，只能自己补一个更美好的说法。</li>
        <li><strong>留一个能打通的电话，并确保搜店名时它在第一屏。</strong>客人从 AI 的回答里动了心，下一步是找你，不是研究你的品牌史。</li>
      </ol>

      <h2>什么时候需要找人帮忙</h2>
      <p>如果三句话测完，你发现六个平台里有的说你、有的说隔壁、有的干脆查无此店，那已经不是改一段文字能解决的：要重排公开信息、补结构化的事实页、再把咨询入口接通。星禾元亨的 ¥499 轻诊断体验包就是做这件事的——六平台对照表、信息缺口清单、三个优先动作、一个最小闭环，交付物固定，做完可以不继续。</p>
      <p>想先弄懂为什么「排名靠前却没被提到」，可接着看<a href="/articles/hotel-ota-rank-but-ai-missing/">OTA 排名第一，为什么 AI 里查无此店？</a>；想知道前台如何接住客人的追问，看<a href="/articles/hotel-front-desk-ai-wrong-answer/">客人说「AI 讲你们停车免费」，前台该怎么答？</a>。</p>''',
    basis='文中问法与体检项依据星禾元亨酒店轻诊断标准流程整理；',
    faq=[
        ('AI 说错我家信息，是不是交钱就能让它马上改？', '不能。AI 抓取和回答的节奏由平台决定，任何一方都无法保证更新时间。能做的是把公开可控制的页面改对、改一致，然后用同一组问题定期复测，看错误有没有减少。'),
        ('我只做一家店，值得测吗？', '越是单店越值得。大集团有专门团队维护公开信息，单体店经常是官网三年没动、公众号停在开业那篇，AI 最容易说错的就是这一类。'),
        ('测出来全是「没报我」，是不是该多发文章？', '先别急着发。发之前先确认官网、地图、点评、OTA 四处信息是不是一致——源头不一致，发得越多，AI 读到的矛盾越多。'),
    ],
    cta_title='今晚就测一遍，再决定要不要投入',
    cta_desc='三句话、三个平台，先把现状看清楚。需要对照表时用 ¥499 体验包。',
    keywords=['酒店 AI 可见度', 'AI 自测', '酒店经营', '场景问法', '信息一致性', '轻诊断'],
)

# ---------- 02 OTA第一 ----------
build(
    slug='hotel-ota-rank-but-ai-missing',
    title='OTA 排名第一，为什么 AI 里查无此店？',
    desc='OTA 排名和 AI 回答用的不是同一套依据：前者看平台内销量评分，后者读公开可抓取的文字页面。本文讲清两个池子的差别、客人问的是场景不是店名、以及今晚能查的三件事。',
    eyebrow='酒店经营 / 公开信息与 AI 回答',
    topic='OTA 排名与 AI 可见度',
    answer='因为 OTA 的排名和 AI 的回答，用的根本不是同一套依据。OTA 排名看的是平台内的销量、评分、点击和转化；AI 回答时读的是公开可抓取的文字——官网、地图商户页、点评、公众号、可索引的文章。你在 OTA 里排第一，但如果这些公开页面里几乎没有「你家的名字 + 具体场景 + 可核对的数字」，AI 就没有材料可以说你。',
    body='''      <h2>两个池子，别混着算</h2>
      <table class="fact-table">
        <tr><th>维度</th><th>OTA 排名</th><th>AI 回答</th></tr>
        <tr><td>依据</td><td>平台内销量、评分、点击、转化</td><td>公开可抓取的文字页面</td></tr>
        <tr><td>你在哪被看见</td><td>OTA 内的列表页</td><td>用户问一句话后的回答框</td></tr>
        <tr><td>谁能改</td><td>平台运营、价格、评价</td><td>你自己的官网、公众号、地图页、公开文章</td></tr>
        <tr><td>排第一意味着</td><td>在 OTA 里更容易被点开</td><td>对 AI 回答没有直接影响</td></tr>
      </table>
      <p>关键那句：<strong>AI 不会去 OTA 后台读你的排名数字。</strong>它读的是文字。你花了几年把 OTA 做到前面，如果官网只有一张封面图和一句「欢迎光临」，等于在 AI 那个池子里几乎没留痕迹。</p>

      <h2>客人问的是场景，不是店名</h2>
      <p>这解释了为什么「排名第一」帮不上忙。客人打开 AI 时，很少说「我要订某某酒店」——那是他已经决定之后的事。他问的是：</p>
      <ul>
        <li>「茂名河东哪家酒店离地铁近又能开会？」</li>
        <li>「带老人住，茂名哪几家酒店有电梯、不用爬楼？」</li>
        <li>「凌晨到店，茂名河东哪家酒店前台 24 小时？」</li>
      </ul>
      <p>这些问题里<strong>没有你的店名</strong>。AI 要从公开资料里凑出答案，就得找到「某家酒店 + 地铁 / 会议 / 电梯 / 24 小时」这样的句子。你的 OTA 页面上可能有这些信息，但如果它只存在于平台的结构化字段里、没有对应的公开文字页，AI 就读不到。</p>

      <h2>一笔能对答案的账</h2>
      <p>一个商圈有 30 家酒店，AI 回答一个场景问题时通常报 3–5 家。如果你在这 30 家里没有可抓取的场景句，你进这 3–5 家的概率就不是「排名靠后一点」，而是<strong>接近零</strong>——因为候选名单里根本没有你。做体检时常用的动作，是把同一句场景问题问三个 AI，看报出来的名单里有没有这家店。不少单体店第一次测，三个平台的名单里都找不到自己——不是因为店不好，是因为公开资料里没有那句话。</p>

      <h2>今晚能查的三件事</h2>
      <ol>
        <li><strong>搜自己的店名，看第一屏。</strong>有没有官方入口？电话对不对？还是清一色的第三方聚合页？</li>
        <li><strong>把上面三句场景问法，分别问三个 AI。</strong>记下报出来的店名，看有没有你。</li>
        <li><strong>对照四处口径：</strong>OTA 酒店介绍、点评页、公众号、地图商户信息。房型名、早餐、停车、取消政策——这四项最容易打架。</li>
      </ol>
      <p>三项里只要有一项答案是「不知道」或「没有」，你就找到了最短的那块板。测法细节见<a href="/articles/hotel-3-minute-ai-check/">今晚花 3 分钟，用一句话测测 AI 认不认你家酒店</a>。</p>

      <h2>什么情况下这事儿不急</h2>
      <p>诚实地说，不是每家店都该马上做这件事。以下情况可以先放一放：</p>
      <ul>
        <li><strong>价格本身没竞争力：</strong>同商圈同档贵 200 元，内容拉不回来。先把定价和房型理顺。</li>
        <li><strong>没有承接能力：</strong>搜店名第一屏找不到官方入口，电话打不通，从看到到下单要跳四五步。先修这条路径。</li>
        <li><strong>只想 30 天保订单：</strong>公开信息的建设和观察是按季度看的，前 1–3 个月几乎看不到变化是常态。</li>
      </ul>
      <p>反过来，适合做的条件是：单店或小规模连锁、老板能直接拍板、愿意每季度看一次趋势、接受「不承诺排名与订单」。想看配套的前台应答方法，可接着看<a href="/articles/hotel-front-desk-ai-wrong-answer/">客人说「AI 讲你们停车免费」，前台该怎么答？</a>。</p>''',
    basis='文中平台差异与准入条件依据星禾元亨酒店轻诊断标准流程整理；所举行业节奏为公开记录；',
    faq=[
        ('我在 OTA 上投了广告，AI 会因此更常提到我吗？', '没有直接关系。广告影响的是 OTA 内的曝光和点击，AI 回答依据的是公开可抓取的信息。两者不是同一个池子。'),
        ('是不是多发文章就能被 AI 报出来？', '不一定。先看现有公开信息是否一致、有没有覆盖客人真实会问的场景句。源头不一致时，发得越多矛盾越多。另外，收录和引用由平台决定，任何一方都不能保证。'),
        ('多久能看到变化？', '按季度看趋势，不要对单月波动下结论。行业里公开的记录是高频问题在第四个月才稳定出现，会议类最慢、长住类最快。具体节奏取决于现有信息基础和更新频率。'),
    ],
    cta_title='先看清两个池子的差别',
    cta_desc='用六个平台对照表，看看 AI 回答里到底有没有你。',
    keywords=['酒店 OTA', 'AI 回答', '场景问法', '公开信息', '酒店获客', '可见度'],
)

# ---------- 03 前台怎么答 ----------
build(
    slug='hotel-front-desk-ai-wrong-answer',
    title='客人说「AI 讲你们停车免费」，前台该怎么答？',
    desc='客人拿 AI 的错误回答来前台时，先别辩解。前台三步应答法：接住、给准话、记下来；附四列错题本格式与一周复测流程，把错误变成可改进的公开信息。',
    eyebrow='酒店经营 / 一线接待与信息回写',
    topic='前台应答与信息回写',
    answer='先别急着纠正客人，也别说「AI 乱讲」。前台只需要做三件事——接住、给准话、记下来。AI 说错不可怕，可怕的是店里没人知道它被说错了，下一位客人还会带着同样的期待进门。',
    body='''      <h2>一个真实会发生的场景</h2>
      <p>客人拖着行李到前台：「你们不是免费停车吗？AI 说有的。」你的停车场只有 8 个车位，先到先得，从来没说过「免费无限停」。这时候三种回答，效果完全不同：</p>
      <ul>
        <li>「AI 乱讲的，别信」——客人觉得你在推卸，也解决不了他现在要停车的问题。</li>
        <li>「我们车位不多，你看着办吧」——客人还是不满意，而且你没留下任何信息。</li>
        <li><strong>「我们确实有停车位，8 个，先到先得，今天还有空位，我带您过去。另外我记一下您是在哪看到的『免费停车』，我们那边的信息该更新了。」</strong></li>
      </ul>
      <p>第三种回答做了三件事：给了准确答案、解决了当下问题、把错误收进了店里的数据。</p>

      <h2>前台三步应答法</h2>
      <p><strong>第一步：接住，不辩解。</strong>客人不是在质疑你的诚信，他是拿着一个信息来核对。先承认「这个问题问得对」，他的防御心就降下来了。</p>
      <p><strong>第二步：给准话，用数字。</strong>别说「车位比较紧张」，说「8 个车位，先到先得，现在还有 X 个」。别说「早餐看情况」，说「含单早，加早 38 元一位」。数字能对答案，形容词不能。</p>
      <p><strong>第三步：记下来，当天回写。</strong>这是最容易被省掉、也最值钱的一步。</p>

      <h2>错题本怎么记（四列就够）</h2>
      <table class="fact-table">
        <tr><th>客人原话</th><th>哪个平台说的</th><th>正确答案</th><th>回写日期</th></tr>
        <tr><td>「AI 说你们免费停车」</td><td>豆包</td><td>8 个车位，先到先得，未承诺免费</td><td>2026-12-03（示例）</td></tr>
        <tr><td>「AI 说含双早」</td><td>元宝</td><td>2026-06 起改单早，加早 38 元/位</td><td>2026-12-03（示例）</td></tr>
        <tr><td>「AI 说离地铁 5 分钟」</td><td>DeepSeek</td><td>实际步行约 12 分钟，隔壁店 5 分钟</td><td>2026-12-04（示例）</td></tr>
      </table>
      <p>记的时候注意两点：<strong>只记客人原话，不加工</strong>；<strong>只记你确认过的事实，不推断</strong>。这份表不是给 AI 看的，是给你自己看的——它告诉你公开信息里哪几处在拖后腿。表中数据为示例，非真实客户记录。</p>

      <h2>为什么「记下来」比「当场辩赢」重要</h2>
      <p>你纠正的是一个客人，但看到那条错误回答的可能是一百个客人。AI 说的是公开能抓到的文字——只要你官网、公众号、地图、点评里有一处还写着旧信息，它就会继续那么说。正确的顺序是：</p>
      <ol>
        <li>前台记下客人原话；</li>
        <li>当天交给负责公开信息的人；</li>
        <li>48 小时内改掉自己能控制的页面（官网 / 公众号 / 地图商户页）；</li>
        <li>OTA 酒店介绍同步；</li>
        <li>一周后用同一句问法复测，看错误还在不在。</li>
      </ol>

      <h2>一周攒 3 条，一个月就是 12 条</h2>
      <p>前台每天接待几十组客人，真正被问到、且答不上来的高频错点其实就那么几条。一周认真记 3 条，一个月 12 条，其中大概有一半会重复——那就是你最该优先修的 6 处。这比「每月发 30 篇文章」实在得多：每一条都来自真实客人，每一条改完都能复测。想知道错误最初是怎么进到 AI 回答里的，可看<a href="/articles/hotel-ota-rank-but-ai-missing/">OTA 排名第一，为什么 AI 里查无此店？</a>。</p>''',
    basis='文中应答流程与错题本格式依据星禾元亨酒店轻诊断标准流程整理；表格数据为示例；',
    faq=[
        ('客人拿 AI 的回答来理论，直接说是 AI 错了会不会更好？', '不建议。客人当下要的是准确答案和解决方案，不是一场关于 AI 可靠性的讨论。先解决他的问题，再把错误收进错题本，是对双方都更省事的做法。'),
        ('前台没时间记怎么办？', '只记「客人原话 + 哪个平台」两列就够，正确答案可以当天补。一个班次记一条，不算负担。关键是别让信息断在前台。'),
        ('改了官网和公众号，AI 会立刻改口吗？', '不能保证。抓取和回答节奏由平台决定。能做的是把自己能控制的页面改对、改一致，然后用固定的问题定期复测。把「改了」和「AI 改口了」分开记录，才看得出效果。'),
    ],
    cta_title='把客人的每一句追问，变成一次可见度改进',
    cta_desc='六平台对照表能帮你定位错误来自哪一页公开信息。',
    keywords=['酒店前台', 'AI 说错', '应答话术', '错题本', '信息回写', '复测'],
)

# ---------- 04 ¥499 能拿到什么 ----------
build(
    slug='what-499-light-diagnosis-delivers',
    title='¥499 轻诊断体验包，到底能拿到什么？',
    desc='¥499 是星禾元亨入门体验产品的固定价，交付五样固定物：体检评分卡、六平台对照表、信息缺口清单、三个优先动作、一个最小闭环。本文写清交付范围、周期与不承诺事项。',
    eyebrow='服务说明 / 轻诊断体验包',
    topic='¥499 体验包交付说明',
    answer='这是一次固定价 ¥499、固定交付物的 AI 可见度轻诊断体验包。用一组不含品牌词的真实采购问题，在六个 AI 平台上测一遍，把「AI 说错的、漏掉的、讲不准的」抄给你看。不承诺收录、不承诺推荐、不承诺获客，做完可以不继续。',
    body='''      <p>很多企业想先弄清一件事：客户向 AI 提问时，能不能找到我、讲得准不准。这个问题不弄清楚，投广告、改官网、找服务商都容易踩空。¥499 体验包就是把这个现状一次性看清楚的低门槛入口。</p>

      <h2>499 元能拿到哪五样东西</h2>
      <table class="fact-table">
        <tr><th>交付物</th><th>具体内容</th><th>你怎么用</th></tr>
        <tr><td>① 10 分钟体检评分卡</td><td>身份核对、场景覆盖、口径一致、可核对程度、承接路径五项，各打 0/1/2 分，满分 10</td><td>重点不是总分，是哪项是 0 分——那是先补的地方</td></tr>
        <tr><td>② 六平台对照表</td><td>同一句真实采购问法在六个 AI 平台并排对照：报出了谁、引用了什么、有没有你</td><td>当场复现，不写漂亮结论</td></tr>
        <tr><td>③ 信息缺口清单</td><td>逐条列出 AI 回答里说错、说漏、讲不准的信息及对应公开来源</td><td>知道要改哪一页，不是笼统地「多发文」</td></tr>
        <tr><td>④ 三个优先动作</td><td>按投入产出排序，每件写清做什么、为什么先做</td><td>直接排优先级，不用自己猜</td></tr>
        <tr><td>⑤ 一个最小闭环</td><td>选一条产品线或一个门店场景，给一周内可跑起来的第一个动作</td><td>小范围先验证，再决定加不加投入</td></tr>
      </table>
      <p>另附一页「暂不建议做什么」，明确列出当前阶段不值得投入的事，避免把钱花在优先级低的地方。</p>

      <h2>交付周期与需要你配合什么</h2>
      <p>固定 ¥499，一次一付，不含后续服务。资料齐全并确认问法后 <strong>3 个工作日内交付</strong>；需要补充资料或确认的时间不计入。你只需提供：公司名称、官网或公开页面链接、主打产品或服务、3–5 条客户常问问题。没有官网也能做，但可核对的内容会更少，评分卡会如实标注。</p>

      <h2>明确不承诺什么</h2>
      <p>不承诺搜索收录、AI 引用或推荐、排名、咨询量或成交量；不代运营账号、不改你的价格体系、不刷点评、不堆关键词。收录、引用与成交属于外部结果，受平台规则和信源质量影响，任何一方都无法预先保证。体验包只交付<strong>可核对的诊断过程与发现</strong>，不把结果写进承诺。</p>
      <p>做完之后，体验包独立交付，不捆绑后续服务，不推销。是否继续由你决定。正式服务按诊断结果与范围另行报价——<strong>¥499 不是正式项目的报价或折扣版</strong>，两者是不同层级的产品。</p>

      <h2>适合谁，不适合谁</h2>
      <p><strong>适合先做：</strong>想先弄清「客户向 AI 提问时能不能找到我、讲得准不准」的实体企业与本地门店——酒店、美容、汽修、餐饮、制造业、本地服务。尤其是准备投广告、做官网或找服务商，但不确定问题出在哪的。</p>
      <p><strong>可以直接谈正式服务：</strong>已经明确要改官网、建企业知识库或做持续陪跑，范围清楚的企业。这类情况可跳过体验包，直接<a href="/contact/">沟通正式服务</a>，从轻诊断阶段开始。想看一个具体行业的自查方法，可先读<a href="/articles/hotel-3-minute-ai-check/">今晚花 3 分钟，用一句话测测 AI 认不认你家酒店</a>。官方报价口径见<a href="/services/pricing-approach/">按诊断结果报价，不设固定套餐价</a>。</p>''',
    basis='依据星禾元亨 ¥499 轻诊断体验包现行交付清单与对外边界说明整理；',
    faq=[
        ('499 元能看到什么？', '五样固定物：10 分钟体检评分卡、六平台对照表、信息缺口清单、三个优先改进动作、一个最小可执行闭环。另附一页「暂不建议做什么」。全部可核对，不含结论包装。'),
        ('499 元保证收录或 AI 推荐吗？', '不保证。搜索收录、AI 引用与推荐、咨询和成交都是外部结果，受平台规则和信源质量影响，任何服务商都无法预先保证。本体验包只交付可核对的诊断过程与发现，不把结果写进承诺。'),
        ('做完体验包必须继续买大项目吗？', '不必。体验包是独立产品，做完即可结束，不捆绑后续服务，也不推销。是否继续由你看完诊断结果后自行决定；如果要做正式项目，另行按范围报价。'),
        ('这和「按诊断结果报价、不设固定价」冲突吗？', '不冲突。星禾元亨的正式服务不设固定套餐价，按诊断结果和企业实际情况报价；¥499 是入门体验产品的固定价，交付物固定且范围很小，用于让企业低门槛先看清楚现状。两者是不同层级，体验包不是正式服务的折扣版。'),
        ('哪些企业适合先做这个体验包？', '适合想先弄清「客户用 AI 找服务时能不能找到我、讲得准不准」的实体企业与本地门店（酒店、美容、汽修、餐饮、制造业等）。如果已有明确项目范围、要直接做官网改造或知识库建设，可跳过体验包直接沟通正式服务。'),
    ],
    cta_title='用 499 元，先把问题看清楚',
    cta_desc='加微信或打电话，备注「499 体验包 + 行业」，确认资料后开始。',
    keywords=['¥499', '轻诊断', '体验包', '六平台对照表', '信息缺口清单', '交付物'],
)
