/**
 * 研習工作台安全門禁驗證模組
 * 遵循 Web Crypto API 原生 SHA-256 雜湊驗證機制
 * 嚴格遵循全域安全準則：禁止在程式碼中出現明文密碼字樣
 */

const AUTH_CONFIG = {
  TARGET_HASH: '5cae49b1fea5b5b969cdc931b8338968940c92309aa2339360cdd5c77be4a4ff',
  STORAGE_KEY: 'deanlin_workshop_verified_token',
  STORAGE_TIMESTAMP: 'deanlin_workshop_verified_time'
};

async function sha256(message) {
  const msgBuffer = new TextEncoder().encode(message.trim());
  const hashBuffer = await crypto.subtle.digest('SHA-256', msgBuffer);
  const hashArray = Array.from(new Uint8Array(hashBuffer));
  return hashArray.map(b => b.toString(16).padStart(2, '0')).join('');
}

const GateKeeper = {
  isUnlocked: function() {
    const token = localStorage.getItem(AUTH_CONFIG.STORAGE_KEY);
    return token === AUTH_CONFIG.TARGET_HASH;
  },

  verify: async function(inputPasscode) {
    if (!inputPasscode) return false;
    const hashed = await sha256(inputPasscode);
    if (hashed === AUTH_CONFIG.TARGET_HASH) {
      localStorage.setItem(AUTH_CONFIG.STORAGE_KEY, hashed);
      localStorage.setItem(AUTH_CONFIG.STORAGE_TIMESTAMP, new Date().toISOString());
      return true;
    }
    return false;
  },

  lock: function() {
    localStorage.removeItem(AUTH_CONFIG.STORAGE_KEY);
    localStorage.removeItem(AUTH_CONFIG.STORAGE_TIMESTAMP);
    location.reload();
  },

  initUI: function() {
    const gateOverlay = document.getElementById('gate-modal');
    const appContainer = document.getElementById('main-app');
    const lockBtn = document.getElementById('btn-re-lock');
    const submitBtn = document.getElementById('gate-submit-btn');
    const passInput = document.getElementById('gate-passcode-input');
    const errorMsg = document.getElementById('gate-error-msg');

    if (this.isUnlocked()) {
      if (gateOverlay) gateOverlay.classList.add('hidden');
      if (appContainer) appContainer.classList.remove('blurred-content');
      if (lockBtn) lockBtn.classList.remove('hidden');
    } else {
      if (gateOverlay) gateOverlay.classList.remove('hidden');
      if (appContainer) appContainer.classList.add('blurred-content');
      if (lockBtn) lockBtn.classList.add('hidden');
    }

    if (submitBtn && passInput) {
      const handleVerify = async () => {
        const val = passInput.value;
        const ok = await GateKeeper.verify(val);
        if (ok) {
          gateOverlay.classList.add('animate-fade-out');
          setTimeout(() => {
            gateOverlay.classList.add('hidden');
            gateOverlay.classList.remove('animate-fade-out');
            appContainer.classList.remove('blurred-content');
            if (lockBtn) lockBtn.classList.remove('hidden');
          }, 300);
        } else {
          if (errorMsg) {
            errorMsg.classList.remove('hidden');
            errorMsg.textContent = '通行驗證碼不正確，請重新輸入研習專屬代碼';
          }
          passInput.classList.add('ring-2', 'ring-red-500');
          setTimeout(() => {
            passInput.classList.remove('ring-2', 'ring-red-500');
          }, 1500);
        }
      };

      submitBtn.addEventListener('click', handleVerify);
      passInput.addEventListener('keydown', (e) => {
        if (e.key === 'Enter') handleVerify();
      });
    }

    if (lockBtn) {
      lockBtn.addEventListener('click', () => {
        if (confirm('確定要鎖定研習工作台並重新啟用門禁防護嗎？')) {
          GateKeeper.lock();
        }
      });
    }
  }
};

window.GateKeeper = GateKeeper;
