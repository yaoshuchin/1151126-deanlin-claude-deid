/**
 * 林鼎淵老師研習工作台核心應用程式 (app.js)
 * 涵蓋字型切換（中、大、特大）、布景切換（淺、深、綠、藍）、
 * 雙網站鏡像分頁切換、提示詞庫檢索與門禁防護
 */

document.addEventListener('DOMContentLoaded', () => {
  // 1. 初始化門禁系統
  if (window.GateKeeper) {
    window.GateKeeper.initUI();
  }

  // 2. 初始化布景與字型控制
  initThemeAndFontControls();

  // 3. 初始化導覽標籤切換
  initNavigationTabs();

  // 4. 初始化各分頁模組
  initHeaderAndOverview();
  initPromptsGallery();
  initResourcesView();

  // 5. 啟用 Lucide 圖標
  if (window.lucide) {
    window.lucide.createIcons();
  }
});

// Toast 提示工具
function showToast(message, type = 'success') {
  const container = document.getElementById('toast-box');
  if (!container) return;

  const toast = document.createElement('div');
  toast.className = `toast-item px-5 py-3 rounded-xl shadow-xl flex items-center gap-3 text-sm font-semibold transition-all ${
    type === 'success' ? 'bg-slate-900 text-white border border-slate-700' : 'bg-red-600 text-white'
  }`;

  const iconName = type === 'success' ? 'check-circle' : 'alert-circle';
  toast.innerHTML = `<i data-lucide="${iconName}" class="w-5 h-5 text-emerald-400"></i> <span>${message}</span>`;
  container.appendChild(toast);

  if (window.lucide) window.lucide.createIcons();

  setTimeout(() => {
    toast.style.opacity = '0';
    toast.style.transform = 'translateY(10px)';
    setTimeout(() => toast.remove(), 300);
  }, 2400);
}

// 頂部控制列：布景與字型大小切換
function initThemeAndFontControls() {
  const savedTheme = localStorage.getItem('deanlin_theme') || 'light';
  const savedFontSize = localStorage.getItem('deanlin_font_size') || 'medium';

  setTheme(savedTheme, false);
  setFontSize(savedFontSize, false);

  // 綁定布景切換按鈕
  document.querySelectorAll('.btn-theme-choice').forEach(btn => {
    btn.addEventListener('click', () => {
      const theme = btn.getAttribute('data-theme-val');
      setTheme(theme, true);
    });
  });

  // 綁定字型大小切換按鈕
  document.querySelectorAll('.btn-font-choice').forEach(btn => {
    btn.addEventListener('click', () => {
      const size = btn.getAttribute('data-font-val');
      setFontSize(size, true);
    });
  });
}

window.setTheme = function(themeName, showNotice = false) {
  document.documentElement.setAttribute('data-theme', themeName);
  localStorage.setItem('deanlin_theme', themeName);

  document.querySelectorAll('.btn-theme-choice').forEach(btn => {
    if (btn.getAttribute('data-theme-val') === themeName) {
      btn.classList.add('active');
    } else {
      btn.classList.remove('active');
    }
  });

  const themeLabels = { light: '淺色', dark: '深色', green: '綠色', blue: '藍色' };
  if (showNotice) {
    showToast(`已切換為【${themeLabels[themeName] || themeName}】布景主題`);
  }
};

window.setFontSize = function(sizeName, showNotice = false) {
  document.documentElement.setAttribute('data-font-size', sizeName);
  localStorage.setItem('deanlin_font_size', sizeName);

  document.querySelectorAll('.btn-font-choice').forEach(btn => {
    if (btn.getAttribute('data-font-val') === sizeName) {
      btn.classList.add('active');
    } else {
      btn.classList.remove('active');
    }
  });

  const fontLabels = { medium: '標準中字', large: '大字級', xlarge: '特大字級' };
  if (showNotice) {
    showToast(`已切換字型大小為【${fontLabels[sizeName] || sizeName}】`);
  }
};

// 導覽標籤切換
function initNavigationTabs() {
  const tabs = document.querySelectorAll('.nav-tab-btn');
  const sections = document.querySelectorAll('.tab-section');

  tabs.forEach(tab => {
    tab.addEventListener('click', () => {
      const targetId = tab.getAttribute('data-tab');

      tabs.forEach(t => t.classList.remove('active'));
      sections.forEach(s => s.classList.add('hidden'));

      tab.classList.add('active');
      const targetSection = document.getElementById(targetId);
      if (targetSection) {
        targetSection.classList.remove('hidden');
        window.scrollTo({ top: 0, behavior: 'smooth' });
      }

      if (window.lucide) window.lucide.createIcons();
    });
  });
}

// 模組一：頂部英雄區與核心研習概覽
function initHeaderAndOverview() {
  const meta = window.COURSE_DATA?.meta;
  const modules = window.COURSE_DATA?.modules || [];

  if (meta) {
    const courseTitle = document.getElementById('course-title');
    const courseSubtitle = document.getElementById('course-subtitle');
    const lecturerName = document.getElementById('lecturer-name');
    const lecturerRole = document.getElementById('lecturer-role');
    const lecturerBio = document.getElementById('lecturer-bio');

    if (courseTitle) courseTitle.textContent = meta.title;
    if (courseSubtitle) courseSubtitle.textContent = meta.subtitle;
    if (lecturerName) lecturerName.textContent = meta.lecturer.name;
    if (lecturerRole) lecturerRole.textContent = meta.lecturer.role;
    if (lecturerBio) lecturerBio.textContent = meta.lecturer.bio;
  }

  // 渲染四大核心模組卡片
  const modulesContainer = document.getElementById('modules-grid');
  if (modulesContainer && modules.length) {
    modulesContainer.innerHTML = modules.map(m => `
      <div class="theme-panel p-6 rounded-2xl shadow-sm hover:shadow-md transition-all flex flex-col justify-between">
        <div>
          <div class="flex items-center justify-between mb-4">
            <span class="px-3 py-1 text-xs font-bold rounded-full bg-blue-100 text-blue-700 tracking-wider">${m.badge}</span>
            <span class="text-2xl font-black text-slate-400">#${m.num}</span>
          </div>
          <h3 class="text-xl font-bold mb-2 leading-snug">${m.title}</h3>
          <p class="text-sm font-semibold text-blue-500 mb-3">${m.subtitle}</p>
          <p class="text-sm theme-text-muted mb-4 line-clamp-3 leading-relaxed">${m.summary}</p>
          
          <div class="space-y-2 mb-4 bg-black/5 dark:bg-white/5 p-3.5 rounded-xl border border-black/5 dark:border-white/10">
            <h4 class="text-xs font-bold uppercase tracking-wider flex items-center gap-1.5">
              <i data-lucide="check-circle-2" class="w-3.5 h-3.5 text-emerald-500"></i> 實戰精華重點
            </h4>
            <ul class="text-xs theme-text-muted space-y-1.5 list-disc list-inside">
              ${m.keyTakeaways.slice(0, 3).map(k => `<li>${k}</li>`).join('')}
            </ul>
          </div>
        </div>

        <button onclick="openModuleDetailModal('${m.id}')" class="w-full mt-2 py-2.5 px-4 bg-blue-600 hover:bg-blue-700 text-white rounded-xl text-xs font-semibold flex items-center justify-center gap-2 transition-colors">
          <span>深入閱讀 SOP 步驟與指令範例</span>
          <i data-lucide="arrow-right" class="w-3.5 h-3.5"></i>
        </button>
      </div>
    `).join('');
  }
}

// 打開模組細節 Modal
window.openModuleDetailModal = function(moduleId) {
  const mod = window.COURSE_DATA?.modules.find(m => m.id === moduleId);
  if (!mod) return;

  const modal = document.getElementById('module-modal');
  const content = document.getElementById('module-modal-content');

  content.innerHTML = `
    <div class="flex items-center justify-between border-b border-slate-200 dark:border-slate-700 pb-4 mb-4">
      <div class="flex items-center gap-3">
        <span class="px-3 py-1 bg-blue-600 text-white text-xs font-bold rounded-full">${mod.badge}</span>
        <h3 class="text-xl font-extrabold">${mod.title}</h3>
      </div>
      <button onclick="closeModuleModal()" class="text-slate-400 hover:text-slate-700 p-1 rounded-lg">
        <i data-lucide="x" class="w-6 h-6"></i>
      </button>
    </div>

    <p class="text-sm font-semibold text-blue-500 mb-3">${mod.subtitle}</p>
    <p class="text-sm theme-text-muted mb-6 leading-relaxed bg-blue-500/10 p-4 rounded-xl border border-blue-500/20">${mod.summary}</p>

    <h4 class="text-base font-bold mb-3 flex items-center gap-2">
      <i data-lucide="list-checks" class="w-5 h-5 text-blue-500"></i> 標準實踐 SOP 步驟
    </h4>
    <div class="space-y-3 mb-6">
      ${mod.steps.map(s => `
        <div class="p-3.5 bg-black/5 dark:bg-white/5 rounded-xl border border-black/5 dark:border-white/10 transition-all">
          <div class="font-bold text-sm mb-1">${s.title}</div>
          <div class="text-xs theme-text-muted leading-relaxed">${s.desc}</div>
        </div>
      `).join('')}
    </div>

    <h4 class="text-base font-bold mb-2 flex items-center gap-2">
      <i data-lucide="code" class="w-5 h-5 text-indigo-500"></i> 實戰指令 / 規格範例
    </h4>
    <div class="relative bg-slate-900 text-slate-200 p-4 rounded-xl text-xs font-mono overflow-x-auto mb-4 border border-slate-800">
      <pre>${escapeHtml(mod.codeSample)}</pre>
      <button onclick="navigator.clipboard.writeText(\`${mod.codeSample.replace(/`/g, '\\`')}\`); showToast('範例指令已複製至剪貼簿！');" class="absolute top-3 right-3 px-3 py-1 bg-slate-800 hover:bg-slate-700 text-slate-300 rounded-lg text-xs flex items-center gap-1.5 transition-colors">
        <i data-lucide="copy" class="w-3.5 h-3.5"></i> 複製範例
      </button>
    </div>
  `;

  modal.classList.remove('hidden');
  if (window.lucide) window.lucide.createIcons();
};

window.closeModuleModal = function() {
  const modal = document.getElementById('module-modal');
  if (modal) modal.classList.add('hidden');
};

// 模組二：20 組提示詞庫展示與互動產生器
let currentCategory = 'all';
let currentSearch = '';

function initPromptsGallery() {
  const prompts = window.PROMPTS_DATA || [];
  const categories = ['all', ...new Set(prompts.map(p => p.category))];

  // 渲染分類按鈕
  const catNav = document.getElementById('prompt-categories');
  if (catNav) {
    catNav.innerHTML = categories.map(cat => `
      <button onclick="filterPromptsByCategory('${cat}')" class="prompt-cat-btn px-4 py-2 rounded-xl text-xs font-bold transition-all ${
        cat === 'all' ? 'bg-blue-600 text-white shadow-sm' : 'bg-black/5 dark:bg-white/10 text-slate-700 dark:text-slate-200'
      }" data-cat="${cat}">
        ${cat === 'all' ? '全部提示詞 (20)' : cat}
      </button>
    `).join('');
  }

  // 搜尋事件監聽
  const searchInput = document.getElementById('prompt-search-input');
  if (searchInput) {
    searchInput.addEventListener('input', (e) => {
      currentSearch = e.target.value.trim().toLowerCase();
      renderFilteredPrompts();
    });
  }

  renderFilteredPrompts();
}

window.filterPromptsByCategory = function(cat) {
  currentCategory = cat;
  document.querySelectorAll('.prompt-cat-btn').forEach(btn => {
    if (btn.getAttribute('data-cat') === cat) {
      btn.className = 'prompt-cat-btn px-4 py-2 rounded-xl text-xs font-bold transition-all bg-blue-600 text-white shadow-sm';
    } else {
      btn.className = 'prompt-cat-btn px-4 py-2 rounded-xl text-xs font-bold transition-all bg-black/5 dark:bg-white/10 text-slate-700 dark:text-slate-200';
    }
  });
  renderFilteredPrompts();
};

function renderFilteredPrompts() {
  const container = document.getElementById('prompts-grid');
  if (!container) return;

  const prompts = window.PROMPTS_DATA || [];
  const filtered = prompts.filter(p => {
    const matchesCat = currentCategory === 'all' || p.category === currentCategory;
    const matchesSearch = !currentSearch ||
      p.id.toLowerCase().includes(currentSearch) ||
      p.title.toLowerCase().includes(currentSearch) ||
      p.template.toLowerCase().includes(currentSearch) ||
      p.tags.some(t => t.toLowerCase().includes(currentSearch));
    return matchesCat && matchesSearch;
  });

  const countBadge = document.getElementById('prompts-count-badge');
  if (countBadge) countBadge.textContent = `共 ${filtered.length} 個模板`;

  if (filtered.length === 0) {
    container.innerHTML = `
      <div class="col-span-full py-16 text-center text-slate-400">
        <i data-lucide="search-x" class="w-12 h-12 mx-auto mb-3 text-slate-400"></i>
        <p class="text-base font-semibold">找不到符合「${escapeHtml(currentSearch)}」的提示詞模板</p>
        <p class="text-xs text-slate-400 mt-1">請嘗試更換關鍵字或切換全部分類</p>
      </div>
    `;
  } else {
    container.innerHTML = filtered.map(p => `
      <div class="prompt-card rounded-2xl p-5 shadow-sm flex flex-col justify-between">
        <div>
          <div class="flex items-center justify-between mb-3">
            <span class="text-xs font-bold font-mono px-2.5 py-1 bg-black/5 dark:bg-white/10 rounded-lg">#${p.id}</span>
            <span class="text-xs font-semibold px-2 py-0.5 rounded-full bg-blue-500/10 text-blue-500">${p.category}</span>
          </div>
          
          <h4 class="text-base font-extrabold mb-2 flex items-center gap-2">
            <i data-lucide="${p.icon || 'file-text'}" class="w-4 h-4 text-blue-500"></i>
            <span>${p.title}</span>
          </h4>

          <div class="flex flex-wrap gap-1 mb-3">
            ${p.tags.map(t => `<span class="text-[10px] font-medium px-2 py-0.5 bg-black/5 dark:bg-white/5 rounded-md border border-black/5 dark:border-white/10 theme-text-muted">#${t}</span>`).join('')}
          </div>

          <p class="text-xs bg-black/5 dark:bg-white/5 p-3 rounded-xl border border-black/5 dark:border-white/10 line-clamp-4 leading-relaxed mb-4 font-mono select-all theme-text-muted">
            ${escapeHtml(p.template)}
          </p>
        </div>

        <div class="grid grid-cols-2 gap-2 mt-2 pt-3 border-t border-black/5 dark:border-white/10">
          <button onclick="quickCopyPrompt('${p.id}')" class="w-full py-2 bg-black/5 dark:bg-white/10 hover:bg-black/10 text-xs font-bold rounded-xl flex items-center justify-center gap-1.5 transition-colors">
            <i data-lucide="copy" class="w-3.5 h-3.5"></i>
            <span>一鍵複製</span>
          </button>
          <button onclick="openPromptCustomizer('${p.id}')" class="w-full py-2 bg-blue-600 hover:bg-blue-700 text-white rounded-xl text-xs font-bold flex items-center justify-center gap-1.5 shadow-sm transition-colors">
            <i data-lucide="sliders" class="w-3.5 h-3.5"></i>
            <span>填空自訂</span>
          </button>
        </div>
      </div>
    `).join('');
  }

  if (window.lucide) window.lucide.createIcons();
}

window.quickCopyPrompt = function(id) {
  const p = window.PROMPTS_DATA?.find(item => item.id === id);
  if (!p) return;
  navigator.clipboard.writeText(p.template).then(() => {
    showToast(`提示詞 [${p.id} - ${p.title}] 已複製至剪貼簿！`);
  });
};

window.openPromptCustomizer = function(id) {
  const p = window.PROMPTS_DATA?.find(item => item.id === id);
  if (!p) return;

  const modal = document.getElementById('prompt-modal');
  const titleElem = document.getElementById('customizer-title');
  const bodyElem = document.getElementById('customizer-body');

  titleElem.innerHTML = `<span class="font-mono text-blue-500">#${p.id}</span> ${p.title} 客製化工作台`;

  bodyElem.innerHTML = `
    <div class="space-y-4">
      <div>
        <label class="block text-xs font-bold uppercase tracking-wider mb-2">原版核心指令架構</label>
        <div class="p-3 bg-black/5 dark:bg-white/5 rounded-xl text-xs font-mono border border-black/5 dark:border-white/10 leading-relaxed max-h-36 overflow-y-auto theme-text-muted">
          ${escapeHtml(p.template)}
        </div>
      </div>

      <div>
        <label class="block text-xs font-bold uppercase tracking-wider mb-1.5">
          填入自訂變數或待處理文字
        </label>
        ${p.variables.map((v, idx) => `
          <div class="mb-3">
            <span class="text-xs font-bold text-blue-500 mb-1 block">${v.name}</span>
            <textarea id="custom-var-${idx}" rows="4" class="w-full p-3 rounded-xl border border-slate-300 dark:border-slate-700 bg-white dark:bg-slate-900 focus:ring-2 focus:ring-blue-500 focus:outline-none text-xs font-mono" placeholder="${escapeHtml(v.placeholder)}"></textarea>
          </div>
        `).join('')}
      </div>

      <div>
        <div class="flex items-center justify-between mb-1.5">
          <label class="text-xs font-bold uppercase tracking-wider">即時組合完成之完整提示詞</label>
          <span class="text-[11px] theme-text-muted">已自動加上開頭引導與自訂內容</span>
        </div>
        <textarea id="custom-assembled-output" rows="6" readonly class="w-full p-3 rounded-xl bg-slate-900 text-emerald-400 font-mono text-xs border border-slate-800 focus:outline-none"></textarea>
      </div>

      <div class="flex justify-end gap-3 pt-2 border-t border-slate-200 dark:border-slate-700">
        <button onclick="closePromptCustomizer()" class="px-4 py-2 bg-black/5 dark:bg-white/10 hover:bg-black/10 rounded-xl text-xs font-semibold">關閉</button>
        <button onclick="copyAssembledPrompt('${p.id}')" class="px-5 py-2 bg-blue-600 hover:bg-blue-700 text-white rounded-xl text-xs font-bold flex items-center gap-2 shadow-sm">
          <i data-lucide="copy" class="w-4 h-4"></i>
          <span>複製組裝後提示詞</span>
        </button>
      </div>
    </div>
  `;

  const updateAssembly = () => {
    let assembled = p.template + '\n\n【使用者提供之具體內容與參數】：\n';
    p.variables.forEach((v, idx) => {
      const input = document.getElementById(`custom-var-${idx}`);
      const val = input ? input.value.trim() : '';
      assembled += `■ ${v.name}：\n${val || `(請在此填入${v.name})`}\n\n`;
    });
    const out = document.getElementById('custom-assembled-output');
    if (out) out.value = assembled;
  };

  p.variables.forEach((_, idx) => {
    const el = document.getElementById(`custom-var-${idx}`);
    if (el) el.addEventListener('input', updateAssembly);
  });

  updateAssembly();

  modal.classList.remove('hidden');
  if (window.lucide) window.lucide.createIcons();
};

window.closePromptCustomizer = function() {
  const modal = document.getElementById('prompt-modal');
  if (modal) modal.classList.add('hidden');
};

window.copyAssembledPrompt = function() {
  const out = document.getElementById('custom-assembled-output');
  if (!out) return;
  navigator.clipboard.writeText(out.value).then(() => {
    showToast('組裝後提示詞已複製至剪貼簿！可直接貼給 AI 進行對話！');
    closePromptCustomizer();
  });
};

// 模組五：教學資源與文獻展示
function initResourcesView() {
  const resources = window.COURSE_DATA?.resources || [];
  const container = document.getElementById('resources-list');
  if (!container) return;

  container.innerHTML = resources.map(r => `
    <div class="theme-panel p-5 rounded-2xl shadow-sm hover:border-blue-500 transition-all flex flex-col justify-between">
      <div>
        <div class="flex items-center justify-between mb-3">
          <span class="text-xs font-bold px-2.5 py-0.5 rounded-full ${r.isLocal ? 'bg-emerald-100 text-emerald-800 dark:bg-emerald-950 dark:text-emerald-300' : 'bg-blue-100 text-blue-800 dark:bg-blue-950 dark:text-blue-300'}">${r.type}</span>
          ${r.isLocal ? '<span class="text-xs theme-text-muted font-mono">本機實體檔案</span>' : '<span class="text-xs theme-text-muted">外部推薦連結</span>'}
        </div>
        <h4 class="text-base font-extrabold mb-2">${r.title}</h4>
        <p class="text-xs theme-text-muted mb-4 leading-relaxed">${r.desc}</p>
      </div>

      <div>
        ${r.isLocal ? `
          <a href="${r.file}" download class="w-full py-2.5 px-4 bg-emerald-600 hover:bg-emerald-700 text-white rounded-xl text-xs font-bold flex items-center justify-center gap-2 transition-colors">
            <i data-lucide="download" class="w-4 h-4"></i>
            <span>下載原版教材檔案 (.docx)</span>
          </a>
        ` : `
          <a href="${r.url}" target="_blank" rel="noopener noreferrer" class="w-full py-2.5 px-4 bg-blue-600 hover:bg-blue-700 text-white rounded-xl text-xs font-bold flex items-center justify-center gap-2 transition-colors">
            <span>瀏覽官方專文或工具</span>
            <i data-lucide="external-link" class="w-3.5 h-3.5"></i>
          </a>
        `}
      </div>
    </div>
  `).join('');
}

// 輔助工具函式
function escapeHtml(string) {
  if (!string) return '';
  return String(string)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#039;');
}
