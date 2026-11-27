const output = document.getElementById('passwordOutput');
const slider = document.getElementById('lengthSlider');
const lengthValue = document.getElementById('lengthValue');
const strengthFill = document.getElementById('strengthFill');
const strengthText = document.getElementById('strengthText');
const entropyText = document.getElementById('entropyText');
const message = document.getElementById('message');
const generateBtn = document.getElementById('generateBtn');

const groups = [
  { id: 'uppercase', chars: 'ABCDEFGHIJKLMNOPQRSTUVWXYZ' },
  { id: 'lowercase', chars: 'abcdefghijklmnopqrstuvwxyz' },
  { id: 'numbers', chars: '0123456789' },
  { id: 'symbols', chars: '!@#$%^&*()-_=+[]{};:,.?/' }
];

function secureRandomInt(max) {
  if (max <= 0) throw new Error('Invalid random range.');
  const range = 0x100000000;
  const limit = range - (range % max);
  const buffer = new Uint32Array(1);
  let value;
  do {
    crypto.getRandomValues(buffer);
    value = buffer[0];
  } while (value >= limit);
  return value % max;
}

function shuffleSecure(items) {
  for (let i = items.length - 1; i > 0; i--) {
    const j = secureRandomInt(i + 1);
    [items[i], items[j]] = [items[j], items[i]];
  }
  return items;
}

function selectedGroups() {
  return groups.filter(group => document.getElementById(group.id).checked);
}

function generatePassword() {
  const chosen = selectedGroups();
  if (!chosen.length) {
    showMessage('Enable at least one character module.', 'error');
    return;
  }

  const length = Number(slider.value);
  const pool = chosen.map(group => group.chars).join('');
  const chars = chosen.map(group => group.chars[secureRandomInt(group.chars.length)]);

  while (chars.length < length) chars.push(pool[secureRandomInt(pool.length)]);
  const password = shuffleSecure(chars).join('');

  output.textContent = password;
  output.classList.remove('flash', 'glitch');
  void output.offsetWidth;
  output.classList.add('flash', 'glitch');
  updateStrength(password.length, pool.length);
  showMessage('New password generated locally. Nothing was uploaded.', 'success');
}

function updateStrength(length, poolSize) {
  const entropy = length * Math.log2(poolSize);
  let level, width, color, detail;
  if (entropy < 40) {
    level = 'WEAK'; width = '25%'; color = '#ff315c'; detail = 'LOW ENTROPY';
  } else if (entropy < 60) {
    level = 'FAIR'; width = '48%'; color = '#ff9b35'; detail = 'MODERATE ENTROPY';
  } else if (entropy < 80) {
    level = 'STRONG'; width = '75%'; color = '#c8e94a'; detail = 'GOOD ENTROPY';
  } else {
    level = 'VERY STRONG'; width = '100%'; color = '#39f6a0'; detail = 'HIGH ENTROPY';
  }
  strengthFill.style.width = width;
  strengthFill.style.background = color;
  strengthText.textContent = level;
  strengthText.style.color = color;
  entropyText.textContent = `${detail} · ~${Math.round(entropy)} BITS`;
}

function showMessage(text, type = '') {
  message.textContent = text;
  message.className = `message ${type}`;
}

slider.addEventListener('input', () => {
  lengthValue.textContent = slider.value;
});

generateBtn.addEventListener('click', () => {
  generateBtn.classList.add('loading');
  generatePassword();
  window.setTimeout(() => generateBtn.classList.remove('loading'), 350);
});

document.getElementById('refreshBtn').addEventListener('click', generatePassword);

document.getElementById('copyBtn').addEventListener('click', async () => {
  const password = output.textContent;
  try {
    await navigator.clipboard.writeText(password);
    showMessage('Password copied to clipboard.', 'success');
    const button = document.getElementById('copyBtn');
    button.innerHTML = '<span class="copy-symbol">✓</span> COPIED';
    window.setTimeout(() => { button.innerHTML = '<span class="copy-symbol">▢</span> COPY'; }, 1300);
  } catch {
    showMessage('Clipboard access unavailable. Select and copy the password manually.', 'error');
  }
});

groups.forEach(group => {
  document.getElementById(group.id).addEventListener('change', () => {
    if (!selectedGroups().length) {
      document.getElementById(group.id).checked = true;
      showMessage('At least one character module must stay enabled.', 'error');
      return;
    }
    generatePassword();
  });
});

generatePassword();
