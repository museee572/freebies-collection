# 羊毛合集

报名就有的免费额度、优惠与福利整理，持续更新。

## 开发者资源情报站（Developer Resource Intel Station）

这个仓库不只是手工维护的清单。`intel_station.py` 用 Exa Search API 定时扫查免费开发者资源（API 额度、免费层、黑客松权益），给每个来源打可信度分，核实过的才进上面的表。

情报判断系统（建设中）：

- **来源分级**：厂商官网定价/活动页为一手来源，聚合帖、转载为二手，只作线索不作依据。
- **交叉核查**：每条额度宣称（金额、免卡与否、截止日期）回官方页面核对，口径对不上不收录。
- **准确率追踪**：按域名记录宣称与核实结果的命中率，长期低命中的来源降权，评估 Exa 搜索结果本身的来源质量。
- **到期复查**：收录条目带截止日期，到期前复查是否续期，过期条目及时下架。

用法：

```bash
EXA_API_KEY=... python3 intel_station.py "free API credits for developers"
```

MIT 许可，欢迎提 issue 纠错过期条目。

## 搜索与抓取

| 名称 | 说明 | 截止日期 | 链接 |
| --- | --- | --- | --- |
| Keenable | 学术计划：学生、教职员工和大学研究人员每月免费 100,000 额度（约 $400），Search、Fetch、SELECT、Monitors 通用，非商业研究与教学，需学校邮箱申请；普通账号每月也有 100,000 次免费请求，不用绑卡 | 长期 | [学术计划](https://keenable.ai/edu) |
| SearchApi | 搜索引擎结果数据接口（SERP API），支持 Google、Bing、Amazon、YouTube、Google AI Mode 等，免费注册送 100 次请求额度，无需信用卡 | 长期 | [官网](https://www.searchapi.io/) |
| Firecrawl | 网页搜索、抓取与交互 API，免费档每月 1,000 credits（约抓 1,000 页），不用绑卡 | 长期 | [官网](https://www.firecrawl.dev/) |
| Parallel | 面向 AI Agent 的网页搜索与研究 API（Search、Extract、Task、Monitor 等），每月最多 5,000 次请求免费，注册最高送 $80 奖励、每月 $5 免费额度，初创企业可申请最高 $250 credits | 长期 | [定价页](https://parallel.ai/pricing) |
| You.com API | 网页搜索、内容提取与深度研究 API，注册送 $100 额度（$10 注册到账 + $90 验证后到账，60 天有效），不用绑卡；另有免 key MCP 每日 100 次 | 长期 | [创业者计划](https://you.com/startup-grant) |
| Exa | 面向 AI Agent 的网页搜索 API，免费档每月 $10 额度 + $10 新手奖励（约 2,500 次 Lite 搜索/月），不用绑卡 | 长期 | [定价页](https://exa.ai/pricing) |
| TinyFish | 搜索与抓取 API，Search/Fetch 完全免费（30 次/分钟），新号送 $8 额度免卡；云浏览器 $0.002/分钟 | 长期 | [定价页](https://www.tinyfish.ai/pricing) |
| Jina AI | Reader 单页转 Markdown（r.jina.ai 前缀），无 key 20 次/分钟；新 key 送 1000 万 token，搜索约 $0.5/千次 | 长期 | [官网](https://jina.ai/) |
| PhantomJsCloud | 云端无头浏览器 API，渲染 JS 页面出 HTML/PDF/截图；免费约 500 页/天，免卡 | 长期 | [官网](https://phantomjscloud.com/) |
| Scrapfly | 网页抓取、云浏览器、截图与结构化提取 API（一把 key 通用额度池），免费档每月 1,000 credits（数据中心 IP 抓取 1 credit/页、JS 渲染 +5），不用绑卡；SOC 2 Type II / ISO 27001 | 长期 | [定价页](https://scrapfly.io/pricing) |
| ZenRows | 网页抓取/提取/爬取 API（西班牙公司，2021 年成立），免费档每月 5,000 credits（普通页 1 credit、JS 渲染 5、强防护页 25），5 并发，不用绑卡；免费档不含云浏览器与住宅代理 | 长期 | [定价页](https://zenrows.com/pricing) |
| Treg Free | AI Agent工具API聚合（澳洲Superdesign运营、开源），一key免卡每天350次免费调用、50次/时，含X/B站/抖音/微博/Reddit搜索、网页搜索抓取、公司融资背景查询；`:free`到限停不转付费，另送$1注册金 | 限时免费 | [免费页](https://treg.to/free) |
| Firmable | B2B公司与联系人数据API/MCP（旧金山+墨尔本，AirTree领投A轮，ISO 27001），注册送$100额度（400 credits，约400个公司/人物档案或1万次Decisions问答），每月1号再送$10（40 credits，月末清零），不用绑卡；搜索免费，档案1 credit/个只收一次 | 长期 | [定价页](https://developer.firmable.ai/pricing) |
| Linkup | 搜索API（2024巴黎、€3M种子+$10M，SOC 2 Type II/ISO 27001），企业邮箱注册送$20/月自动补满（约4,000次标准搜索）；初创申请最高$20,000一次性额度 | 长期 | [初创计划](https://linkup.so/startups) |

## 模型与推理

| 名称 | 说明 | 截止日期 | 链接 |
| --- | --- | --- | --- |
| 基元律动 | 实名认证奖励 ¥18；35+ 大模型 API 调用，不定时灰测免费调用 | 长期 | [官网](https://tokenrhythm.studio/i/rf_tr_JGQSNQ?share_id=df6ad307-c852-4ea2-af09-0eead51894b5) |
| Sophnet | 注册送 ¥100；可调用大模型、云算力，每日签到得 token | 长期 | [官网](https://www.sophnet.com?code=DBK7L9) |
| SiliconFlow（硅基流动） | 注册及实名认证赠 ¥16，兼容主流国产大模型、部分免费额度 | 2026-12-31 | [官网](https://cloud.siliconflow.cn/i/votJKqZO) |
| Perplexity API | 部分新账户一次性 $10 额度（添加后 60 天过期）；注册额度单独不能解锁 Agent API，需另购额度；无需订阅 Pro | 长期 | [活动说明](https://www.perplexity.ai/help-center/en/articles/10354847-api-payment-and-billing) |
| 开放传神（OpenCSG） | 注册送 ¥30、报名黑客松送 ¥20、实名认证送 ¥30，到手接近 ¥100；支持国产大模型 | 长期 | [活动页](https://opencsg.com/academy/hackathon/b71a9b25-cd68-4632-bc0b-22833e18517a?invite=eEK-jfFmbCRJw37VlOnmyg) |
| TokenRouter | API 网关（OpenAI 兼容）；`deepseek/deepseek-v4.1-flash-1214-free` 输入输出全免费，1M 上下文，注册免卡，零余额并发 5，免费容量有限、稳定性不保证 | 限时（无结束日期） | [官网](https://www.tokenrouter.com/) |
| NVIDIA NIM | 免费推理：开发者计划免费调用 160+ 模型端点，40 次/分钟、无日上限，免卡 | 长期 | [官网](https://build.nvidia.com/) |
| IFM K2 Horizon | 旗舰375B-A23B API免费10M token/天/key，512K上下文，免卡 | 长期 | [限额说明](https://docs.ifm.ai/docs/limits.md) |
| Requesty | LLM API 网关（OpenAI 兼容），免费模型含 Gemma 4 31B、Nemotron 3 Ultra 550B 等，新组织 200 次/天、20 次/分钟，零余额免绑卡；部分免费模型供应商可能留存或用数据训练，敏感数据慎用 | 长期 | [免费模型](https://requesty.ai/free-models) |
| Tripo AI | AI 3D 模型生成，Studio 免费档每月 200 credits（约 13 个模型，公开模型、非商用）；OpenAPI 首次生成 key 送 2,000 credits（约 $20），免绑卡 | 长期 | [定价页](https://tripo3d.ai/pricing) |
| Meta Model API | 注册送 $20 额度（Muse 系列模型），仅美国开发者 | 长期 | [官网](https://dev.meta.ai/) |
| 阿里云百炼 | 新用户 70+ 模型各送 100 万 Token（合计 7000 万+），90 天有效，需实名；注意关自动付费 | 长期 | [官网](https://bailian.console.aliyun.com/) |
| 火山方舟（豆包） | 每模型送 50 万 Token，Doubao-Lite 永久免费；安心体验模式默认关，记得手动开防欠费 | 长期 | [官网](https://www.volcengine.com/product/ark) |
| Intel Tiber AI Cloud | 免费 Jupyter 笔记本（Gaudi/Max GPU 共享），免卡；实例需申请审核 | 长期 | [官网](https://ai.cloud.intel.com/) |
| Qualcomm AI Hub | 免费端侧模型优化：编译/量化/云端真机测性能，优化模型免费下载 | 长期 | [官网](https://aihub.qualcomm.com/) |
| Empero | 德国人工智能研究实验室，不定期上线免费模型灰度测试 | 长期 | [官网](https://empero.org/) |
| Deepgram | 语音 AI API（语音转文字、文字转语音、语音 Agent），注册送 $200 额度（约 700 小时转写），永不过期，不用绑卡 | 长期 | [定价页](https://deepgram.com/pricing) |
| Speechmatics | 语音转文字 API（多语言、实时转写），注册送 $100 额度（12 个月有效），不用绑卡 | 长期 | [定价页](https://www.speechmatics.com/pricing) |
| AssemblyAI | 语音 AI API（转写、语音理解），注册送 $50 额度、永不过期，不用绑卡 | 长期 | [定价页](https://www.assemblyai.com/pricing) |
| Gladia | 语音转文字 API（100+ 语言、说话人分离），新账号送 €50 额度、1 年有效（约 294 小时异步转写），预付钱包、用完再充值；法国公司、OVH 集团旗下，SOC 2 Type II / ISO 27001 | 长期 | [定价页](https://www.gladia.io/pricing) |
| Cartesia | 语音 AI API（TTS/STT，Sonic 模型支持中文等 44 种语言、低延迟），免费档每月 20,000 credits（TTS 约 2 万字符/月），不用绑卡；免费档无商用授权，商用需 Pro（$5/月起） | 长期 | [定价页](https://cartesia.ai/pricing) |
| Speechify API | 文字转语音 API（Simba 模型，Simba 3.5 支持 48 种语言），免费档每月 500,000 字符（Simba 3.5 为 333,000 字符），不用绑卡，含商用授权，用完暂停至下月 | 长期 | [定价页](https://speechify.ai/pricing) |
| Bland Speech | 文字转语音 API（Bland 自研模型，2023 年创立、累计融资超 $100M），新账号送 50,000 字符免费额度、额度不过期，之后 $0.04/千字符按量付费 | 长期 | [官网](https://www.bland.ai/speech) |
| Éist | 文字转语音 API（爱尔兰电子书朗读应用团队自营 GPU，无付费档），邮箱注册免卡，每天最多 10 小时生成音频（首 1 小时保底、其余按服务余量释放），48 个音色含中文，OpenAI 兼容接口，含商用授权（公开产品需标注来源、音频文件带标识勿去除）；文本仅内存处理、不落盘不训练，服务为尽力而为、关停提前 30 天通知 | 长期 | [官方说明](https://eist.app/blog/free-text-to-speech-api) |
| 蚂蚁数科DTMaaS | 大模型聚合API（DeepSeek/Kimi/Qwen等），免费1000 Credits，填邀请码`EGZFCM9N`得2000，免卡 | 长期 | [邀请注册](https://maas.antdigital.com/invite/EGZFCM9N) |
| Sakana Code | 日本 Sakana AI 编程智能体（开源），从 Sakana Code 登录 API 平台送 $10 额度（默认 Fugu Max v2 模型），新老账号均可、每号一次，限前 5,000 个账号，额度到账后 1 个月有效 | 2027-01-31 | [官网](https://sakana.ai/code/) |
| StepFun StepUp Hackathon | 阶跃星辰全球线上黑客松（2026-12-29 至 2027-01-08，用 Step Code + Step 5 做 Agents/游戏/插件），最多接收 100 名参与者，每位入选者送 $50 Step 5 API 额度（报名申请、入选才有，非报名即得）；报名 2027-01-01 07:00 PT 截止 | 2027-01-01 | [报名表](https://forms.gle/6SVdmZxVhqxyui4b6) |
| Databricks | 【避坑】14天试用最高$400额度免绑卡，但实测AI网关只有Qwen3.5/GPT OSS/Llama/Gemma等开源小模型，官方清单的闭源Claude/GPT/Gemini旗舰开不了，GLM/Kimi也不露面；界面像迷宫，400刀是噱头，不值得折腾 | 长期 | [试用页](https://www.databricks.com/try-databricks) |
| Runware | 生成式AI推理API（图像/视频/音频/3D/LLM一把key），初创计划申请制：最高送$1,000额度、审核定额，额度不过期、全平台模型可用；需已上线产品+公司域名邮箱（Gmail不行），申请时不用先注册账号 | 长期 | [初创计划](https://runware.ai/startup-program) |
| Gradium | 语音AI API（TTS/STT/克隆，Kyutai团队分拆、种子轮$70M扩至$100M、NVIDIA参投），初创计划申请制：入选送6个月M计划免费、54M credits（官方称价值$2,000+，约1,200小时TTS）；另有Free档每月45k credits | 长期 | [初创计划](https://gradium.ai/startups) |
| Murf AI | 文字转语音API（2020年创立、融资$11.5M、SOC 2 Type II），初创孵化计划申请制：送$1,500 credits/3个月；资格为成立2年内、10人以下、有官网与有效用例 | 长期 | [初创计划](https://murf.ai/startup-program) |
| fal | 生成式媒体推理API，欧洲/亚洲初创计划申请制：审核通过送$1,000额度起、月消费达标升至$5,000；需生成式媒体为产品核心+真实用户/traction或机构投资背书，通常有简短intro call核定额度，每家公司每3个月可申请一次 | 长期 | [初创计划](https://fal.ai/startup-program) |
| Rime AI | TTS语音API（2022旧金山、$24M Series A M13领投，SOC 2 Type II），Free档每月$50用量月月续（约1,000-1,600分钟TTS），免卡；不支持中文，英文配音/语音agent用 | 长期 | [定价页](https://rime.ai/pricing) |
| ElevenLabs | TTS语音AI头部（$500M轮估值$11B口径），初创Grant申请制送33,000,000字符/12个月（官方估值$5,500+，含TTS/STT/克隆）；需企业邮箱+产品叙事，不要求外部融资（第三方口径） | 长期 | [初创Grant](https://elevenlabs.io/startup-grants) |
| LiveKit | 实时语音/视频基础设施（$100M Series C，SOC 2 Type II），初创计划约$23K总值：$10K云额度+7家推理伙伴各$1K（含Gradium/Rime等TTS）+Scale档一年；需<50人、融资<$5M、语音为产品核心+公开网站 | 长期 | [初创计划](https://livekit.com/startups) |
| Zoom AI Launchpad | Zoom旗下AI Services（上市公司），申请最高$150,000平台额度（STT/翻译/摘要/语音生成，分档口径未官网核），名额有限 | 长期 | [Launchpad](https://zoom.ai/ai-launchpad) |

## 云计算与部署

| 名称 | 说明 | 截止日期 | 链接 |
| --- | --- | --- | --- |
| Oracle Cloud（甲骨文云） | 免费计算：ARM 2 OCPU / 12GB + 2 台 AMD 小机、200GB 存储、每月 10TB 流量，永久免费；另送 $300（30 天）。需绑卡，ARM 常缺货 | 长期 | [免费套餐](https://www.oracle.com/cloud/free/) |
| Google Cloud（GCP） | 免费计算：每月 1 台 e2-micro（美国区）+ 30GB 磁盘；新账号另送 $300（90 天）。需绑卡 | 长期 | [免费套餐](https://cloud.google.com/free) |
| AWS | 免费额度：新账号 $100 + 探索服务最高再得 $100，Free plan 6 个月；30+ 服务 Always Free 限额 | 长期 | [免费套餐](https://aws.amazon.com/free/) |
| Microsoft Azure | 免费计算：B1s 小机（1核1G）每月 750 小时免 12 个月，东京/香港线路好，每月约 100GB 出站流量；另送 $200 额度（30 天），需绑卡 | 长期 | [免费套餐](https://azure.microsoft.com/free/) |
| IBM Cloud | 新账号送 $200 额度（30 天有效，不可用于第三方产品），另有 40+ Lite 永久免费产品（含 Watson TTS 每月 10,000 字符）；需绑卡做身份验证（小额预授权），超额按量扣费，记得删资源 | 长期 | [免费套餐](https://www.ibm.com/products/cloud/free) |
| Apply.build | 免费计算：0.5 vCPU / 512MB / 5GB，部署 GitHub 应用，免卡 | 长期 | [官网](https://apply.build/pricing) |
| DCDeploy | 免费计算：1 核 / 512MB 实例，支持 Docker 部署，每月 1TB 出站流量 | 长期 | [官网](https://dcdeploy.com/pricing) |
| Railway | 免费计算：每月 $5 用量，单服务最高 1 vCPU / 512MB，含数据库，空闲休眠，免卡 | 长期 | [官网](https://railway.com/pricing) |
| MoorHost | Railway 同类 PaaS：免费档每月 $5 用量（前两月 $10），2 项目、单服务 1 vCPU / 512MB / 1GB 盘，含数据库，15 分钟空闲休眠，法兰克福 AWS，免卡 | 长期 | [官网](https://moorhost.com/) |
| Hugging Face | 免费计算：Spaces 托管模型/应用（CPU 基础档），另有免费推理额度，免卡 | 长期 | [官网](https://huggingface.co/) |
| Clever Cloud | 免费计算：注册送额度，自动部署/扩缩，开发版 PostgreSQL 免费，免卡 | 长期 | [官网](https://www.clever.cloud/pricing) |
| SnapDeploy | 免费计算：4 个容器（0.25 vCPU / 512MB），每月 100 小时，空闲休眠，免卡 | 长期 | [官网](https://snapdeploy.dev/pricing) |
| Ampt | 免费计算：JS 应用部署在 AWS，免费档每月 50,000 次调用 | 长期 | [官网](https://getampt.com/pricing) |
| Choreo（WSO2） | 免费计算：5 个组件 + 每月 $100 额度 | 长期 | [官网](https://wso2.com/choreo/) |
| DomCloud | 免费计算：Linux 托管，1GB 存储、每月 1GB 流量，支持 SSH / GitHub CI/CD | 长期 | [官网](https://domcloud.co) |
| Flightcontrol（Ravion） | 免费部署：Git 推送到自己 AWS 账号，单人无限项目/部署，AWS 资源费自付 | 长期 | [官网](https://flightcontrol.dev/pricing) |
| Northflank | 免费计算：每月 $20 资源（2 服务 + 2 任务 + 1 数据库），不休眠，需绑卡验证 | 长期 | [官网](https://northflank.com/pricing) |
| PikaPods | 免费额度：注册送 $5，开源应用一键托管（$1.80/月起），免卡 | 长期 | [官网](https://www.pikapods.com/) |
| Gigalixir | 免费计算：1 个不休眠实例 + 免费 PostgreSQL，Elixir/Phoenix 托管，需绑卡验证不扣费 | 长期 | [官网](https://gigalixir.com/) |
| Cloady | 免费计算：0.5 vCPU / 1GB / 5GB，每月 10GB 出站流量，免卡（部分区域） | 长期 | [官网](https://cloady.com/) |
| Fly.io | 免费计算：绑卡每月 $5 用量（免卡一次性 $1/7天），最多 3 台小机；超 $5 当月整月按标准价计费，Free 档无专用 IPv4；私人代理条款未明禁但可酌情停号，社区有跑代理被要求升档的警告 | 长期 | [官网](https://fly.io/pricing) |
| Replicas | 云端编码 Agent 沙箱（Claude Code、Codex、Cursor 等跑在隔离 Linux VM），新组织送 $100 用量、无需绑卡、无时间限制；模型费用不含，需自带 Claude/OpenAI 账号或 API key | 长期 | [定价页](https://replicas.dev/pricing) |
| Steel | AI Agent 云浏览器基础设施，免费 Launch 档一次性送 $30 额度（浏览器 $0.10/小时），不用绑卡 | 长期 | [定价页](https://steel.dev/pricing) |
| Prized | 免费计算：新号送 $30、不用绑卡（每人一次，重复注册无额度）；2核4G 24小时约 $25/月，$30约够5周，免费额度机器闲置30分钟自动暂停；SSH加密隧道接入，SOC 2 认证中 | 长期 | [官网](https://prized.dev/) |
| Runta | AI Agent云端运行时（a16z领投$20M种子），注册送$50额度免绑卡，试用上限32 vCPU/64 GiB，2核4G约跑300小时；额度只抵用量不能买月包，用完停不自动扣费，暂停收内存+磁盘、关机只收磁盘 | 长期 | [定价页](https://runta.com/pricing/) |
| Kamatera | 云服务器 30 天免费试用：1 台配置最高 $100 的服务器（NVMe SSD、1TB 进出流量），需绑卡（限额内不扣费，试用结束前删机免自动收费）；1995 年成立的老牌云厂商，25 个数据中心含香港/东京/新加坡 | 长期 | [免费试用](https://www.kamatera.com/free-trial/) |
| T Cloud Public | 德国电信旗下欧洲主权云（原 Open Telekom Cloud），新签约送 €250 起步额度（券码 `4UTCP250`），额度签约后 2 个月过期、无最低合约期；面向欧洲企业客户、需签约填公司资料，个人未必能开 | 2026-12-31 | [定价页](https://t-cloud-public.com/en/prices) |
| UpCloud | 云服务器试用：标准7天€10、上限2核4G，促销码`boost500`30天$500（以账户显示为准），需绑卡预授权€0-1；芬兰2011年老牌，ISO27001认证，临时开机器够用 | 长期 | [官网](https://upcloud.com/) |
| AgentPhone | 美国VoIP号码API，注册送$5额度免卡，开号$3/月（剩$2），入站短信/来电可接，VoIP号部分平台拒收验证码 | 长期 | [官网](https://agentphone.ai/) |
| ABLENET VPS | 日本老牌 VPS，生产环境免费试用 10 天（Linux/Windows 均可，支持 Docker、Python、Dify/n8n 等自托管），需登记信用卡，10 天内解约完全免费、到期自动解约不自动续费 | 长期 | [免费试用](https://ablenet.jp/vps/trial.html) |
| ReadyServer | 新加坡主机商（2015年成立），东京/香港/新加坡 VPS 新用户免费积分：下载App注册、按App公告栏指引领积分，官方称最长约两周、每周限50名先到先得；基础档1核4G/100GB NVMe、1积分/小时，不限流量；关机仍扣分、删除VPS才停 | 长期 | [官网](https://readyserver.sg/vps-hosting) |
| Civo | 英国云厂商（伦敦，2018 年前后成立），新账号绑卡送 $250 额度，注册后 21 天内绑卡领取、到账后 31 天有效，可用于 CPU/GPU 实例与 Kubernetes；额度过期后按量付费，记得删机 | 长期 | [官方 FAQ](https://civo.com/docs/faq) |
| Kaggle | Google 旗下数据科学平台，Notebooks 免费 GPU 每周约 30 小时配额（官方口径、随资源浮动），免卡，适合跑训练/推理实验 | 长期 | [官方文档](https://kaggle.com/docs/efficient-gpu-usage) |
| OVHcloud | 法国老牌云厂商（欧洲上市），Public Cloud 首个项目送 $200 额度、1 个月有效，可开云服务器/GPU/Kubernetes；需先绑支付方式，额度用完自动按量扣费，记得删项目 | 长期 | [免费试用](https://www.ovhcloud.com/asia/public-cloud/free-trial/) |
| Akamai Cloud（原 Linode） | 新客户送 $100 额度、激活后 60 天有效，可开云服务器（GPU 除外），有东京/大阪区；需绑支付方式验证，试用期内不扣费，额度过期不结转，准备好再注册别提前烧倒计时 | 长期 | [官网](https://www.akamai.com/cloud) |
| 阿里云PAI | 新用户免费GPU：DSW每月250计算时连发3月（A10 24G约35小时/月），DLC训练100计算时，EAS部署500元抵扣金；实名新用户一次、先领后建实例，超额转按量扣费记得关机 | 长期 | [试用中心](https://free.aliyun.com/) |
| RunPod | GPU云（2022年成立、累计融资$122M），初创计划申请制：融资不足$1M的Starter档送$1,000额度（Pods/Serverless/Clusters/Storage通用、发放后1年过期）；需真实公司、公司域名邮箱与真实GPU负载，审核制，已有客户不能领Starter档，申请时不用先注册账号 | 长期 | [初创计划](https://www.runpod.io/startup-program) |
| Phala | 机密计算云（CVM/GPU TEE/隐私模型API），初创计划申请制：最高送$1,000额度、不占股、目标48小时审核；面向全球pre-seed至A轮隐私/可验证AI团队，原型可申、无需TEE经验，额度有效期未公布 | 长期 | [初创计划](https://phala.com/startup-program) |
| Anyscale | Ray原班人马（累计融资约$260M口径），新账号送$100可跑CPU/GPU（约176 T4小时），工作邮箱最高$500条件未公布；绑卡/过期官网未明示，领前确认、耗尽按量付费防实扣 | 长期 | [定价页](https://www.anyscale.com/pricing) |
| AMD Instinct Developer Cloud | AMD官方开发者计划，送$100约50小时Instinct GPU跑推理/微调，另有Token Lab API点数；激活后30天过期，要用GPU时再激活 | 长期 | [开发者云](https://developer.amd.com/cloud-credit/) |
| Neon | Postgres数据库（2025被Databricks收购），免费档免卡长期：100项目、每项目100 CU-hrs/月、1GB存储，超限暂停不扣费 | 长期 | [定价页](https://neon.com/pricing) |
| Cloudflare for Startups | 上市大厂，Tier3自筹档申请$10,000/年抵Workers/R2/D1等用量（Workers AI自2026-12-01不抵）；须营利科技产品+公开网站，个人项目排除 | 长期 | [初创计划](https://www.cloudflare.com/startups/) |
| MongoDB for Startups | 上市大厂，Atlas额度最高$15,000+Voyage AI token，按阶段定额；需≤7年、Series B前、官网+LinkedIn | 长期 | [初创计划](https://www.mongodb.com/solutions/startups) |
| Vonage for Startups | Ericsson子公司（SOC 2 Type II），申请最高$75,000短信/语音/号码API额度；Pre-Seed至Series A、成立<5年+公司网站企业邮箱，表单2027-01-05重开 | 长期 | [初创计划](https://developer.vonage.com/en/startups) |
| Adobe for Startups | 上市大厂2026-11新推，1年免费Firefly Pro Plus+Acrobat Studio+Semrush；成立<5年、融资<$15M+公司网站企业邮箱 | 长期 | [初创计划](https://business.adobe.com/solutions/startups.html) |

## 其他福利

| 名称 | 说明 | 截止日期 | 链接 |
| --- | --- | --- | --- |
| pCloud | 欧洲网盘，送 3 个月 500G 空间 | 长期 | [活动页](https://page.pcloud.com/get500) |
| VPN07 | 十年老机场，本人用了三年，稳定不失联。券码 `VPN07VPN07`，9.9 元套餐实付 1 元，70+ 国家/地区 | 长期 | [注册](https://vpn07.com/index.html#/register?code=THPAgnZc) |
| ola.cv | .cv 域名注册（佛得角 ccTLD），7 位以上域名 $10，首次下单优惠码 `HAXIN26` 减 $10，首年免费，不用绑卡；7 位以下溢价 | 长期 | [官网](https://www.ola.cv/) |
| 故梦吖 API | 免费数据接口平台，33 类 API：热搜榜（百度/微博/抖音/知乎）、天气、IP 查询、壁纸、二维码、翻译等，开放接口调用与 APPKEY 访问 | 长期 | [官网](https://www.gmya.net/api) |
| Nanonets | 文档数据提取/OCR 自动化，注册送 $50 额度、永不过期，不用绑卡 | 长期 | [定价页](https://nanonets.com/pricing) |
| Unstructured | 文档解析 API（PDF/图片/音视频转 LLM 可用结构化文本），个人版注册送 $150 一次性额度，不用绑卡；SOC 2 Type II / ISO 27001 | 长期 | [定价页](https://unstructured.io/pricing) |
| HyperFrames Studio | HeyGen 出品的 AI 视频剪辑（开源框架 Apache 2.0），免费档开局送 5,000 credits、每月 3 条 AI 视频片段、本地导出不限量，不用绑卡；云端导出与去背景需 Pro | 长期 | [定价页](https://hyperframes.studio/pricing) |
| Runway | AI 视频/图像生成，免费档一次性送 125 credits、永不过期不刷新（Gen-4.5 约 12 credits/秒，够试约 10 秒），5GB 存储，不用绑卡 | 长期 | [定价页](https://runwayml.com/en/pricing) |
| Twilio Voice AI Hackathon | Devpost 线上黑客松，注册参赛者可申请 $25 Twilio 优惠码（每人一码、先到先得，限用于黑客松项目；试用账号升级时兑换，试用注册不用绑卡），申请截止 2027-01-22 12:00 PT，码 2027-01-25 过期 | 2027-01-22 | [活动页](https://twilio.devpost.com/) |
| Google Vids | Google AI视频生成，个人Google账号或Workspace账号可免费生成最多25条AI视频（Omni 2.1 Flash + Lyria 3.5），不用付费AI计划，从vids.new进入 | 2027-01-31 | [官方公告](https://blog.google/products-and-platforms/products/workspace/vids-25-videos-offer/) |
| SunnyHacks Jan 2027 | Devpost线上黑客松（2027-01-25开赛、01-31交稿），每位参赛者发赞助商权益码：Tavily搜索API 8,000 credits（约$64、限150份）、.xyz域名首年免费（限150份）、Agentboxd Builder计划1个月等；报名免费，权益码开赛时发放，限量份尽早报名 | 2027-01-31 | [活动页](https://sunnyhacks-jan-2027.devpost.com) |



## AI智能体

| 名称 | 说明 | 截止日期 | 链接 |
| --- | --- | --- | --- |
| Shelled AI | AI编程智能体，码`WINTERHACK`领$100模型额度，覆盖OpenAI/Anthropic/Gemini/Grok，免卡 | 限时 | [官网](https://app.shelled.ai) |
| Hark | 免费个人AI智能体，主模型Opus-5.5能力强，自带云电脑能登网站办事，免卡 | 长期 | [注册](https://hark.com/r/7TSQ4Z) |

## 选购指南知识库

| 名称 | 说明 | 截止日期 | 链接 |
| --- | --- | --- | --- |
| eSIM白卡知识库 | [eSIM白卡知识库 v1.9](esim-guide/README.md) | 长期 | [知识库](esim-guide/README.md) |

<sub>注：部分链接为邀请链接；活动信息以官方页面为准，可能随时结束或调整。</sub>
