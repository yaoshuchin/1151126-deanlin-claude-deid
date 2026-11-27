import json
import os

course_meta = {
    'title': '林鼎淵：串接工具、建立知識庫',
    'subtitle': 'AI Agent 連接器實戰 × 團隊共享第二大腦 × 提示詞模板庫 × 資料去識別化安全防護',
    'date': '2026-11-26',
    'lecturer': {
        'name': '林鼎淵 (Dean Lin)',
        'role': '生成式 AI 實戰講師、全端工程師、技術專欄作者',
        'site': 'https://deanlin.net/',
        'bio': '專注於生成式 AI、AI Agent、工作流程自動化與團隊知識管理。倡導「不要當軟體搬運工，讓 AI Agent 集中處理日常任務」，並研發純前端安全去識別化工具。',
        'avatar': 'https://deanlin.net/images/avatar.jpg'
    },
    'coreConcepts': [
        {'title': '告別搬運工', 'desc': '串接 Connector 讓 AI 直接操作 Gmail、日曆與 Notion，不再跨軟體手動複製貼上。', 'icon': 'refresh-cw'},
        {'title': '專案即大腦', 'desc': '指令 + 文件雙核心驅動，徹底解決「對話越長越笨」與「開新對話重來」痛點。', 'icon': 'cpu'},
        {'title': '打磨工作流', 'desc': 'Prompt 只是起點，透過七步迭代打磨法打造永續運行的 Agent 技能與組織資產。', 'icon': 'layers'},
        {'title': '去識別化防護', 'desc': '資料別直接丟 AI！本機離線遮罩與雙向可逆還原，守護學校個資與資安防線。', 'icon': 'shield-check'}
    ]
}

modules = [
    {
        'id': 'm1',
        'num': '01',
        'badge': '生態串接',
        'title': 'AI 連接器（Connectors）實戰：把任務集中在 AI Agent 完成',
        'subtitle': '告別手動複製貼上，讓 AI 直接介接 Gmail、Google Calendar 與 Notion 知識庫',
        'summary': '傳統工作方式中，我們常在郵件、試算表、行事曆和筆記軟體間切換，人類反而成了最疲憊的搬運工。透過連接器（Connectors），AI Agent 可以直接讀取郵件脈絡、批次建立標籤、將討論自動化建立為行事曆行程，並在授權的 Notion 知識庫中進行限定邊界的出處檢索。',
        'keyTakeaways': [
            '沒有連接器，人類就是搬運工；有了連接器，AI Agent 才是數位助理。',
            'Gmail 實戰：設定分類規則與保險機制，提煉多封信件的核心爭點與待辦事項。',
            'Google Calendar 實戰：自動解析雜亂郵件討論，自動抽取時間、地點、議程並一鍵建立事件。',
            'Notion 知識庫實戰：授權限定範圍，要求 AI 回答必須附上引用出處（Citation），拒絕幻覺瞎掰。',
            '自訂 API 擴充：利用 Access Token 串接 GitLab、學校自建差勤系統或各類 OpenAPI 服務。'
        ],
        'steps': [
            {'title': 'Step 1: 連接 Gmail 郵件中樞', 'desc': '授權 AI Agent 連線 Gmail，設定「只讀取未讀/特定標籤信件」並擬定「草稿確認機制」，避免誤發郵件。'},
            {'title': 'Step 2: 脈絡彙整與智慧標籤', 'desc': '讓 AI 爬梳往返 5~10 封討論信，提取真正決議、待辦負責人，並自動套用合適標籤分類。'},
            {'title': 'Step 3: 串接 Google Calendar 行事曆', 'desc': '將信件中的「下週二下午兩點研習活動」自動轉化為標準結構化 Event，並寫入 Google Calendar。'},
            {'title': 'Step 4: 介接 Notion 內部知識庫', 'desc': '建立知識庫連結，在 Prompt 中限定檢索範圍，要求 AI 僅根據知識庫內容回答並標明頁面出處。'},
            {'title': 'Step 5: 自訂 API 串接無極限', 'desc': '若工具不在官方列表中，透過 RESTful API 與 Bearer Token，自訂輸入輸出 Schema 完成串接。'}
        ],
        'codeSample': """// 範例：Prompt 設定連接器限定範圍與保險機制
你現在是專屬行政秘書，已連接 Gmail 與 Google Calendar。
【任務指引】：
1. 檢索信箱中主旨含有「期末教學觀課」之信件。
2. 彙整所有觀課教師的預約時段與衝突時間。
3. 若發現時間衝突，請直接列出衝突清單，絕不可擅自回信。
4. 若無衝突，請先產生日曆預約預覽表，經我輸入「確認無誤」後再建立至 Google 日曆。"""
    },
    {
        'id': 'm2',
        'num': '02',
        'badge': '第二大腦',
        'title': '專案與團隊知識庫（Projects）：打造不失憶的 AI 共享大腦',
        'subtitle': '新人培訓、交接不用再找 Keyman！指令 + 文件建立永續沉澱的專屬組織記憶',
        'summary': '很多人使用 AI 遇到的最大瓶頸就是：對話串越聊越長，AI 記憶力越來越差、容易胡言亂語；或者開新視窗後，所有背景設定與規則通通得重教一遍。透過專案（Projects）架構，結合「自訂指令 (Instructions)」與「知識庫文件 (Documents)」，能打造一個穩定、可靠且可隨時共享給同仁的專屬 AI 智囊。',
        'keyTakeaways': [
            '對話兩大痛點：痛點① 對話越長 AI 越笨；痛點② 開新對話一切重來。',
            '專案不是另一個對話視窗，而是具備長期記憶與領域規則的第二大腦。',
            '指令＋文件雙核心：指令規範語氣、風格與違規攔截；文件提供標準答案與事實邊界。',
            '即時更新機制：授權 AI 在工作完成後直接編輯、同步更新專案文件，新開視窗立即享有最新資訊。',
            '技能＋連接器＋定時任務：設定自動化排程（如每天早上自動整理並寄送專屬工作日報）。'
        ],
        'steps': [
            {'title': 'Step 1: 建立專案與撰寫核心指令', 'desc': '在專案 Instructions 中規範角色身分、回答邊界、專業用語對齊，以及「找不到資訊時主動承認不瞎掰」之鋼鐵原則。'},
            {'title': 'Step 2: 注入領域知識庫文件', 'desc': '上傳學校章則、校園常見問答、教學規準、行政作業流程等 Word/PDF/Markdown 文件。'},
            {'title': 'Step 3: 嚴格驗證邊界與防幻覺測試', 'desc': '刻意提問知識庫外部的問題或捏造的業務項目，確認 AI 會誠實回答「此項目不在目前手冊規定中」，而非自行捏造。'},
            {'title': 'Step 4: 建立自動化工作流與排程', 'desc': '綁定定時任務（Cron Job），讓專案大腦能在固定時段主動抓取最新數據、生成分析報告並傳送給團隊。'},
            {'title': 'Step 5: 共享專案實現無痛交接', 'desc': '將專案大腦一鍵分享給行政團隊或新進教師，告別「前人離職、經驗歸零」的行政斷層。'}
        ],
        'codeSample': """# 專案 Instructions (系統指令設定範例)
角色定位：南投國中資訊科技教學與行政引導助理
回答原則：
1. 一律依據專案所附之《學校法規手冊》與《教材配置表》作答。
2. 若法規手冊未記載該項規範，請直接回覆：「手冊內無明確規範，建議洽詢教務處教學組。」嚴禁自行推測！
3. 語氣溫和、嚴謹、符合台灣校園行政習慣。"""
    },
    {
        'id': 'm3',
        'num': '03',
        'badge': '工作流心法',
        'title': 'Agent 技能打磨流程（Skills）：教會 AI 一次，他永遠記得',
        'subtitle': '最珍貴的不是別人的 Prompt，而是你經過實戰驗證、持續打磨成果的標準流程',
        'summary': '很多人到處蒐集 Prompt，但往往在實際情境中套用效果不如預期。林鼎淵老師強調：「最珍貴的不是別人的提示詞，而是你打磨出好成果的流程！」透過七步迭代法，從模糊需求到清晰結構，再將完整的對話驗證邏輯封裝成 Skill，讓 AI 永遠保有這項能力。',
        'keyTakeaways': [
            'Prompt 是靜態的，Skill 是動態的工作流邏輯。',
            '七步打磨法：優化提示詞 → 讓 AI 反問 → 補齊資訊 → 引入利害關係人 → 彙整初稿 → 扮演對手挑毛病 → 生成終版。',
            '讓 AI 主動反問是提升輸出精準度最省力的捷徑。',
            '扮演對手（紅隊思考）能有效挖掘計畫漏洞，避免方案在現實被推翻。',
            '被動觸發 vs 主動觸發：依工作場景靈活切換自動輔助或精準手動調用。'
        ],
        'steps': [
            {'title': '步驟 1：優化提示詞', 'desc': '將模糊的「幫我寫個計畫」改寫為帶有目標、受眾、格式與限制條件的結構化指令。'},
            {'title': '步驟 2：要求 AI 提出反問', 'desc': '加上「在開始產出前，請先列出 3~5 個你還需要我補充的關鍵問題」，讓 AI 指出資訊盲區。'},
            {'title': '步驟 3：補齊關鍵背景', 'desc': '逐一回覆 AI 的反問，補足預算、時間、硬體限制與對象特性。'},
            {'title': '步驟 4：引入多方利害關係人', 'desc': '要求 AI 分別站在「學生、家長、行政主管、任課老師」等不同角度提出看法與顧慮。'},
            {'title': '步驟 5：彙整各方觀點出初稿', 'desc': '融合各方回饋，產出第一版兼顧可行性與多元考量的完整企劃案。'},
            {'title': '步驟 6：扮演毒舌對手挑毛病', 'desc': '指令：「現在請你扮演最嚴格的評審委員，對這份企劃提出 3 個最致命的漏洞與推翻理由！」'},
            {'title': '步驟 7：補強防禦並產出終版', 'desc': '針對挑出的漏洞修正細節，補上替代方案與配套措施，產出無懈可擊的最終成品。'}
        ],
        'codeSample': """// 範例：七步打磨法之「讓 AI 反問」與「扮演對手挑毛病」指令
【階段一：反問指令】
我想規劃下學期全校「AI 素養與資訊安全」專題教學活動。
請不要急著產出教案，請先站在資深課發會委員的角度，
列出 4 個你認為最關鍵、但我尚未說明的背景問題來詢問我。

【階段二：紅隊挑刺指令】
現在請你切換為最挑剔的資訊訪視委員，
仔細審閱這份教案大綱，直接指出 3 個在課堂執行中最容易翻車的致命盲點，
並告訴我若遇到突發斷網或學生帳號未滿13歲時該如何解套。"""
    },
    {
        'id': 'm4',
        'num': '04',
        'badge': '資安防護',
        'title': '資料別直接丟 AI！本機純前端去識別化與可逆還原實戰',
        'subtitle': '守護隱私與個資底線：Word、Excel、PDF、TXT 檔案一鍵遮罩與無痛雙向還原',
        'summary': '在學校或公家機關推動 AI 時，最大的資安隱患就是直接將未經處理的學生名冊、家長聯絡簿、學籍資料或公文丟給雲端 AI 模型。林鼎淵老師開發了免費且安全的本機純前端去識別化工具（deanlin.net/data-deidentification/），資料絕不上傳任何伺服器，能在本地即時將姓名、身分證、電話、Email 替換為虛擬代號，待 AI 完成分析處理後，再一鍵還原回真實個資！',
        'keyTakeaways': [
            '資料別直接丟 AI！責任始終在操作者自己身上。',
            '真正安全的工具：運算 100% 在瀏覽器本地完成，資料不上傳伺服器。',
            '雙向可逆遮罩：去識別化後給 AI 做「語法分析、總結、分類」，處理完再「一鍵還原」為真實資訊。',
            '多格式支援：Word (.docx)、Excel (.xlsx)、PDF、純文字 (.txt)。',
            '規格驅動開發（SDD）：從實際業務需求出發，定義精準的遮罩字典與正規表達式。'
        ],
        'steps': [
            {'title': 'Step 1: 匯入待處理檔案', 'desc': '將包含學生個資的班級名單、成績表或行政簽呈拖曳匯入工具。'},
            {'title': 'Step 2: 自動掃描預覽敏感欄位', 'desc': '系統透過 Regex 本機比對姓名、身分證字號、電話、地址與電子信箱，並高亮標記。'},
            {'title': 'Step 3: 人工微調遮罩字典', 'desc': '檢查是否有特殊專有名詞誤判，手動增減遮罩規則，確保重要行政意涵不被破壞。'},
            {'title': 'Step 4: 下載去識別化副本與對照表', 'desc': '匯出已遮罩為「[學生A]、[電話01]」的安全檔案，同時本機下載加密對照表金鑰。'},
            {'title': 'Step 5: 安心上傳 AI 進行各項任務', 'desc': '將安全副本丟給 ChatGPT、Gemini 或 Claude 進行分析、評語產出或統計。'},
            {'title': 'Step 6: 一鍵可逆還原回真實名冊', 'desc': '將 AI 回傳的成果與本機對照表載入，毫秒級一鍵將所有代號還原為原始學生姓名！'}
        ],
        'codeSample': """// 去識別化對照原理示範 (純前端本地運算)
const maskDictionary = {
  "王小明": "[學生001]",
  "0912-345-678": "[聯絡電話001]",
  "A123456789": "[身分證號001]"
};

// 1. 去識別化處理
const cleanText = rawText.replace(/王小明/g, maskDictionary["王小明"]);
// 送交 AI 處理分析...

// 2. 一鍵反向還原
const restoredText = aiResponse.replace(/\\[學生001\\]/g, "王小明");"""
    }
]

deid_demo = {
    'sampleRaw': """【南投國中 115 學年度八年級校外教學聯絡名冊】
導師：林書豪 老師，聯絡電話：0912-345-678，信箱：sh.lin@ntjh.edu.tw
學生名冊：
1. 張子軒（身分證字號：A123456789，緊急聯絡人：張大山 0922-111-222，地址：南投市中興路120號）
2. 陳美玲（身分證字號：B234567890，緊急聯絡人：陳媽媽 0933-444-555，信箱：meiling@gmail.com）
3. 郭承翰（身分證字號：L187654321，家長電話：0955-888-999，備註：對花生過敏）
活動日期：2026年12月15日，集合地點：南投國中大門口川堂。""",
    'sampleMasked': """【南投國中 115 學年度八年級校外教學聯絡名冊】
導師：[教師01] 老師，聯絡電話：[電話01]，信箱：[信箱01]
學生名冊：
1. [學生01]（身分證字號：[身分證01]，緊急聯絡人：[家長01] [電話02]，地址：[地址01]）
2. [學生02]（身分證字號：[身分證02]，緊急聯絡人：[家長02] [電話03]，信箱：[信箱02]）
3. [學生03]（身分證字號：[身分證03]，家長電話：[電話04]，備註：對花生過敏）
活動日期：2026年12月15日，集合地點：南投國中大門口川堂。""",
    'itemsToMask': [
        {'raw': '林書豪', 'masked': '[教師01]', 'type': '教師姓名'},
        {'raw': '0912-345-678', 'masked': '[電話01]', 'type': '手機電話'},
        {'raw': 'sh.lin@ntjh.edu.tw', 'masked': '[信箱01]', 'type': '電子郵件'},
        {'raw': '張子軒', 'masked': '[學生01]', 'type': '學生姓名'},
        {'raw': 'A123456789', 'masked': '[身分證01]', 'type': '身分證字號'},
        {'raw': '張大山', 'masked': '[家長01]', 'type': '緊急聯絡人'},
        {'raw': '0922-111-222', 'masked': '[電話02]', 'type': '手機電話'},
        {'raw': '南投市中興路120號', 'masked': '[地址01]', 'type': '通訊地址'},
        {'raw': '陳美玲', 'masked': '[學生02]', 'type': '學生姓名'},
        {'raw': 'B234567890', 'masked': '[身分證02]', 'type': '身分證字號'},
        {'raw': '陳媽媽', 'masked': '[家長02]', 'type': '緊急聯絡人'},
        {'raw': '0933-444-555', 'masked': '[電話03]', 'type': '手機電話'},
        {'raw': 'meiling@gmail.com', 'masked': '[信箱02]', 'type': '電子郵件'},
        {'raw': '郭承翰', 'masked': '[學生03]', 'type': '學生姓名'},
        {'raw': 'L187654321', 'masked': '[身分證03]', 'type': '身分證字號'},
        {'raw': '0955-888-999', 'masked': '[電話04]', 'type': '手機電話'}
    ]
}

resources = [
    {
        'title': '20 組專業提示詞模板清單 (原版 Word 講義)',
        'type': 'Word 文件 (.docx)',
        'file': 'assets/提示詞模版清單.docx',
        'desc': '研習現場提供之 20 組結構化專業提示詞，包含學術翻譯、教案設計、行事曆生成、評量設計等完整範例。',
        'isLocal': True
    },
    {
        'title': '林鼎淵老師官方網站：生成式 AI 講師實戰筆記',
        'type': '官方網站',
        'url': 'https://deanlin.net/',
        'desc': '涵蓋 Manus、Claude Code、Antigravity、ChatGPT 等深入淺出的 AI Agent 與全端實戰教學。',
        'isLocal': False
    },
    {
        'title': '免費文件去識別化工具（資料不上傳，支援 Word/Excel/PDF/TXT）',
        'type': '實用工具',
        'url': 'https://deanlin.net/data-deidentification/',
        'desc': '林鼎淵老師研發之純前端本機資料遮罩與可逆還原工具，教學與公務資料安全防護利器。',
        'isLocal': False
    },
    {
        'title': '【Manus 連接器教學】別再複製貼上！把任務集中在 AI Agent 完成',
        'type': '精選文章',
        'url': 'https://deanlin.net/blog/202607/manus-connectors/',
        'desc': '深入解說 Gmail、Google Calendar、Notion 知識庫串接與自訂 API 實作手法。',
        'isLocal': False
    },
    {
        'title': '【Manus 專案實戰】把團隊經驗變成 AI 共享大腦',
        'type': '精選文章',
        'url': 'https://deanlin.net/blog/202608/manus-projects-team-knowledge/',
        'desc': '解決對話越聊越笨與重置痛點，以指令加文件打造第二大腦與團隊協作流。',
        'isLocal': False
    },
    {
        'title': '【Manus Skill 技能教學】教會 AI 一次，他永遠記得！',
        'type': '精選文章',
        'url': 'https://deanlin.net/blog/202608/manus-skills/',
        'desc': '最珍貴的是打磨成果的流程，詳解七步迭代法與主被動觸發工作流。',
        'isLocal': False
    },
    {
        'title': '【AI 陷阱 EP3】資料別直接丟 AI！去識別化完整工作流',
        'type': '精選文章',
        'url': 'https://deanlin.net/blog/202610/ai-traps-ep3-data-anonymization/',
        'desc': '解析企業與校園使用 AI 常犯的資安錯誤，手把手教學如何雙向可逆還原。',
        'isLocal': False
    }
]

os.makedirs('data', exist_ok=True)
with open('data/course_data.js', 'w', encoding='utf-8') as f:
    f.write('// 林鼎淵老師研習核心資料庫 (串接工具、建立知識庫)\n')
    f.write('window.COURSE_DATA = {\n')
    f.write('  meta: ' + json.dumps(course_meta, ensure_ascii=False, indent=2) + ',\n')
    f.write('  modules: ' + json.dumps(modules, ensure_ascii=False, indent=2) + ',\n')
    f.write('  deidDemo: ' + json.dumps(deid_demo, ensure_ascii=False, indent=2) + ',\n')
    f.write('  resources: ' + json.dumps(resources, ensure_ascii=False, indent=2) + '\n')
    f.write('};\n')

print('Successfully generated data/course_data.js!')
